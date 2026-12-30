"""Run with python3 -m unittest. No network or spreadsheet engine needed."""

import json
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

from compare import compare, load


class CostTests(unittest.TestCase):
    def setUp(self):
        self.case = load()

    def test_real_prices_sample_customers(self):
        rows = compare(self.case)["results"]
        self.assertEqual(
            [(x["before_cents"], x["after_cents"], x["decision"]) for x in rows],
            [
                (7600, 8500, "review"),
                (11400, 8500, "review"),
                (3800, 4000, "quiet"),
                (3800, 2500, "review"),
                (9500, 9625, "quiet"),
                (11000, 9640, "review"),
            ],
        )

    def test_allowance_and_unknown_overage(self):
        self.case["profiles"] = [dict(seats=2, units=n) for n in (25, 26, 111, 112, 500, 501)]
        rows = compare(self.case)["results"]
        self.assertEqual([x["after_cents"] for x in rows], [2500, 2515, 3790, 3805, 9625, 9640])
        self.assertEqual([x["change_cents"] for x in rows], [-1300, -1285, -10, 5, 5825, 4340])
        self.case["terms"][0]["block_cents"] = None
        rows = compare(self.case)["results"]
        self.assertEqual(rows[-2]["before_cents"], 3800)
        self.assertIsNone(rows[-1]["before_cents"])
        self.assertEqual(rows[-1]["decision"], "check rate")
        self.case["terms"][0]["block_cents"] = 0
        self.assertEqual(compare(self.case)["results"][-1]["before_cents"], 3800)

    def test_whole_blocks_and_seat_cap(self):
        self.case["profiles"] = [dict(seats=10, units=n) for n in (500, 501, 599, 600, 601)]
        self.case["profiles"].append(dict(seats=11, units=0))
        rows = compare(self.case)["results"]
        self.assertEqual([x["before_cents"] for x in rows], [19000, 20500, 20500, 20500, 22000, None])
        self.assertEqual(rows[-1]["decision"], "seat limit")
        self.assertEqual(rows[-1]["after_cents"], 2500)
        self.case["terms"][1]["max_seats"] = 2
        self.assertIsNone(compare(self.case)["results"][0]["after_cents"])

    def test_first_increase_in_whole_gb(self):
        for seats, first in ((2, 112), (3, 239), (4, 366), (5, 492)):
            self.case["profiles"] = [dict(seats=seats, units=n) for n in (first - 1, first)]
            low, high = compare(self.case)["results"]
            self.assertLessEqual(low["change_cents"], 0)
            self.assertGreater(high["change_cents"], 0)

    def test_decide_before_rounding(self):
        self.case["profiles"] = [dict(seats=1, units=0)]
        before, after = self.case["terms"]
        for earlier, later, decision in [
            (0, 0, "quiet"),
            (0, 1, "review"),
            (1, 0, "review"),
            (100_000, 110_000, "review"),
            (100_000, 109_999, "quiet"),
            (100_000, 90_000, "review"),
            (100_000, 90_001, "quiet"),
        ]:
            before["seat_cents"], after["base_cents"] = earlier, later
            self.assertEqual(compare(self.case)["results"][0]["decision"], decision)

    def test_one_new_record(self):
        self.case["terms"].append({**self.case["terms"][1], "base_cents": 3500, "as_of": "2030-01-01"})
        row = compare(self.case)["results"][0]
        self.assertEqual((row["before_cents"], row["after_cents"]), (8500, 9500))

    def test_reject_unclear_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "case.json"
            for section, key, bad in [
                ("terms", "as_of", "2026-04-20"),
                ("terms", "as_of", None),
                ("terms", "source", "https://not a link"),
                ("terms", "usage_source", "https://name@web.example/price"),
                ("terms", "source", "https://web.example:wrong"),
                ("terms", "source", "file:///price"),
                ("terms", "base_cents", None),
                ("terms", "yearly_cents", 5000),
                ("terms", "seat_cents", True),
                ("terms", "block_cents", 0.015),
                ("terms", "block_units", 0),
                ("terms", "max_seats", False),
                ("terms", "max_seats", 0),
                ("terms", "applies_to", ""),
                ("terms", "checked_on", "2026-02-30"),
                ("profiles", "units", -10),
                ("profiles", "seats", "2"),
            ]:
                case = load()
                case[section][-1][key] = bad
                p.write_text(json.dumps(case), encoding="utf-8")
                with self.assertRaises(ValueError):
                    load(p)

    def test_cite_at_least_one_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "case.json"
            del self.case["terms"][0]["usage_source"]
            p.write_text(json.dumps(self.case), encoding="utf-8")
            self.assertEqual(load(p), self.case)
            del self.case["terms"][0]["source"]
            p.write_text(json.dumps(self.case), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "source"):
                load(p)


class WorkbookTests(unittest.TestCase):
    def test_example_links_survive_text_extraction(self):
        path = Path(__file__).with_name("competitor-pricing-tracker.xlsx")
        with ZipFile(path) as book:
            sheet = ET.fromstring(book.read("xl/worksheets/sheet2.xml"))
            refs = ET.fromstring(book.read("xl/worksheets/_rels/sheet2.xml.rels"))
            strings = ET.fromstring(book.read("xl/sharedStrings.xml"))

        # Spreadsheet readers often return the cell text without the underlying link.
        targets = {r.get("Id"): r.get("Target") for r in refs}
        rel_id = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
        links = sheet.findall(".//{*}hyperlink")
        expected = {t[key] for t in load()["terms"] for key in ("source", "usage_source")}
        visible = {targets[link.get(rel_id)] for link in links}
        self.assertLessEqual(expected, visible)
        self.assertEqual(len(visible), 6)
        for link in links:
            cell = link.get("ref")
            index = sheet.findtext(f".//{{*}}c[@r='{cell}']/{{*}}v")
            self.assertEqual(strings[int(index)].findtext("{*}t"), targets[link.get(rel_id)], cell)
