# /// script
# requires-python = ">=3.10"
# dependencies = ["xlsxwriter==3.3.7"]
# ///
"""Build the December 2026 team access worksheet with uv run invites.py FILE.xlsx."""

import sys
from datetime import datetime
from pathlib import Path

import xlsxwriter

from workbook import BLUE, DELTA, INK, PALE, PAPER, RULE, SOFT, TEAL, USD, page, style

SOURCES = [
    ("Render Pro and Hobby", "https://render.com/articles/render-hobby-vs-pro-vs-scale"),
    ("Render outbound rates", "https://render.com/docs/outbound-bandwidth"),
    ("Render workspace access", "https://render.com/docs/platform-features-by-plan"),
    ("Railway Pro and Hobby", "https://railway.com/pricing"),
    ("Railway invoice lines", "https://docs.railway.com/pricing/understanding-your-bill"),
    ("Railway workspace access", "https://docs.railway.com/projects/workspaces"),
    ("Railway project access", "https://docs.railway.com/projects/project-members"),
]


def build(path):
    if path.suffix != ".xlsx" or path.exists():
        sys.exit("Choose a new .xlsx path.")

    with xlsxwriter.Workbook(path) as book:
        book.set_properties({
            "title": "Render and Railway · The first teammate",
            "author": "Clear Signal",
            "created": datetime(2026, 12, 30),
        })
        ws = page(book, "Team access", [12, 163, 100, 160, 123, 118, 158, 12], "H", 37)
        ws.set_portrait()
        ws.set_zoom(95)
        ws.set_default_row(28)
        ws.set_row(1, 42)
        ws.set_row(3, 11)
        ws.set_row(8, 10)
        ws.set_row(14, 10)
        ws.set_row(18, 10)
        ws.set_row(28, 13)
        ws.set_row(35, 13)
        title = style(book, bold=True, font_size=21)
        text = style(book, font_size=11)
        note = style(book, font_color=SOFT)
        head = style(book, bold=True, font_color=TEAL, bottom=1, bottom_color=TEAL)
        small = style(book, font_color=SOFT, font_size=10)
        link = style(book, font_size=10, underline=1, font_color=BLUE)
        entry = dict(bg_color=PAPER, font_color=BLUE, bold=True, align="center", shrink=True)
        total = style(book, num_format=USD, align="center", shrink=True)
        delta = style(book, num_format=DELTA, bold=True, font_color=TEAL,
                      bg_color=PALE, align="center", shrink=True)
        answer = style(book, font_size=12, bold=True, font_color=INK,
                       bottom_color=RULE, bottom=1)
        ws.merge_range("B2:G2", "What does it cost to add a teammate?", title)
        ws.merge_range("B3:G3", "Render and Railway  /  Public USD rates on 30 December 2026  /  One full month before tax", note)
        ws.merge_range("B5:G5", "Two to six people on an existing Pro workspace", head)
        ws.merge_range("B6:G6", "Both Pro plans include unlimited workspace members. At fixed usage, four more seats add $0.", text)
        ws.merge_range("B7:G7", "On Railway, check whether project access would be enough before upgrading a workspace.", text)
        ws.merge_range("B8:G8", "Railway can show a seat count on the invoice. The seat line costs $0.00.", note)
        ws.merge_range("B10:G10", "Moving from Hobby to Pro   /   Replace either blue example with your usage", head)
        for c, name in enumerate(("Provider", "Input", "Unit per month", "Hobby", "Pro", "Extra per month"), 1):
            ws.write(10, c, name, small)
        ws.write("B12", "Render", text)
        ws.write("B13", "Railway", text)
        ws.write_number("C12", 25, style(book, num_format="#,##0", **entry))
        ws.write_number("C13", 15, style(book, num_format=USD, **entry))
        ws.write("D12", "Public traffic (GB)", small)
        ws.write("D13", "Eligible use (USD)", small)
        ws.data_validation("C12", dict(validate="integer", criteria="between", minimum=0, maximum=1000000))
        ws.data_validation("C13", dict(validate="decimal", criteria="between", minimum=0, maximum=1000000))
        for row, (hobby, pro, past, future) in enumerate([
            ("0.15*MAX(0,C12-5)", "25+0.15*MAX(0,C12-25)", 3, 25),
            ("MAX(5,C13)", "MAX(20,C13)", 15, 20),
        ], 12):
            c = f"C{row}"
            precision = f"INT({c})" if row == 12 else f"ROUND({c},2)"
            valid = f"IFERROR(AND(ISNUMBER({c}),NOT(ISLOGICAL({c})),{c}>=0,{c}<=1000000,{c}={precision}),FALSE)"
            for col, formula, fmt, cache in [
                ("E", hobby, total, past),
                ("F", pro, total, future),
                ("G", f"ROUND(F{row}-E{row},2)", delta, future - past),
            ]:
                ws.write_formula(f"{col}{row}", f'=IF({valid},{formula},"Check input")', fmt, cache)
        ws.merge_range("B14:G14", "Use whole GB or USD to the cent, up to 1,000,000. The providers measure different things. Read across.", small)
        ws.merge_range("B16:G16", "What the numbers cover", head)
        ws.merge_range("B17:G17", "Render includes 5 GB on Hobby and 25 GB on Pro. Extra public traffic costs $0.15/GB with a card on file.", text)
        ws.merge_range("B18:G18", "For Railway, enter usage before credits. The minimum covers the first $5 on Hobby and $20 on Pro.", text)
        ws.merge_range("B20:G20", "Terms to check before you change plans", head)

        def reference(row, label, url):
            ws.set_row(row - 1, 22)
            ws.merge_range(f"B{row}:C{row}", label, text)
            ws.merge_range(f"D{row}:G{row}", "", link)
            ws.write_url(f"D{row}", url, link)

        for row, (label, url) in enumerate(SOURCES, 21):
            reference(row, label, url)
        ws.merge_range("B28:G28", "Only the listed charges change. Render compute stays fixed and is omitted. No discounts or trial credits.", note)
        ws.merge_range("B30:G30", "Why you may have seen a different answer", head)
        ws.merge_range("B31:G31", "Each provider describes a seat charge on the other platform. Both pages conflict with current Pro billing.", text)
        for row, label, url in [
            (32, "Railway on Render", "https://docs.railway.com/platform/compare-to-render"),
            (33, "Render on Railway", "https://render.com/articles/render-vs-railway"),
        ]:
            reference(row, label, url)
        ws.merge_range("B34:G34", "For a new quote, start with each provider’s own billing terms above. Check your actual plan name.", text)
        ws.merge_range("B35:G35", "The invitation itself adds no charge on Pro. A plan change can raise your minimum or change allowances.", note)
        ws.merge_range("B37:C37", "Follow changes to these terms", answer)
        ws.merge_range("D37:G37", "", link)
        ws.write_url("D37", "https://tryclearsignal.ai/agents", link)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: uv run invites.py OUTPUT.xlsx")
    build(Path(sys.argv[1]))
