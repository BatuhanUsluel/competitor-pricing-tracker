# /// script
# requires-python = ">=3.10"
# dependencies = ["xlsxwriter==3.3.7"]
# ///
"""Rebuild the two-sheet Render example. Run with uv run workbook.py OUTPUT.xlsx."""

import sys
from datetime import datetime
from hashlib import sha256
from pathlib import Path

import xlsxwriter

from compare import EXAMPLE, compare, load, overage

INK = "#122638"
SOFT = "#495C68"
TEAL = "#035A50"
RED = "#954023"
PALE = "#E9F3EF"
RULE = "#CBD3D6"
BLUE = "#174D92"
PAPER = "#F1F6FD"
USD = '"$"#,##0.00'
DELTA = '+"$"#,##0.00;-"$"#,##0.00;"$0.00"'
PCT = "+0.00%;-0.00%;0.00%"
DATE = "dd mmm yyyy"
ROWS = range(9, 17)
HISTORY = range(21, 29)


def style(book, **args):
    base = dict(font_name="Arial", font_size=11, font_color=INK, valign="vcenter")
    return book.add_format({**base, **args})


def page(book, name, widths, last, rows):
    ws = book.add_worksheet(name)
    ws.hide_gridlines(2)
    ws.set_zoom(90)
    ws.set_tab_color(TEAL if name == "Compare" else SOFT)
    ws.set_landscape()
    ws.set_paper(9)
    ws.set_margins(left=0.32, right=0.32, top=0.3, bottom=0.4)
    ws.fit_to_pages(1, 1)
    ws.center_horizontally()
    ws.print_area(f"A1:{last}{rows}")
    ws.set_footer("&L&9Competitor pricing tracker&R&9&A    &P / &N", {"margin": 0.18})
    for i, px in enumerate(widths):
        ws.set_column_pixels(i, i, px)
    ws.set_default_row(22)
    ws.set_row(0, 7)
    return ws


def price_sheet(book, data):
    ws = page(book, "Compare", [12, 38, 113, 148, 112, 106, 106, 98, 117, 108, 106, 12], "L", 32)
    ws.freeze_panes(3, 0)
    base = dict(bottom=1, bottom_color=RULE)
    title = style(book, font_name="Times New Roman", font_size=28)
    lead = style(book, font_size=11, font_color=SOFT, shrink=True)
    header = style(book, font_size=10, bold=True, shrink=True, bottom=2, bottom_color=INK, align="center")
    sub = style(book, font_name="Times New Roman", font_size=18)
    label = style(book, bold=True, font_size=10)
    choice = style(book, font_color=BLUE, bg_color=PAPER, align="center", bold=True)
    quiet = style(book, **base, font_color=SOFT, font_size=10, align="center")
    answer = style(book, **base, align="center", font_size=10, bold=True)
    entry = dict(**base, font_color=BLUE, bg_color=PAPER, align="center", shrink=True)
    count = style(book, **entry, num_format="#,##0")
    money = style(book, **entry, num_format=USD)
    text = style(book, **entry)
    dated = style(book, **entry, num_format=DATE)
    rate = style(book, **base, num_format=USD, align="right", indent=1, shrink=True)
    change = style(book, **base, num_format=DELTA, align="right", indent=1, bold=True, shrink=True)
    relative = style(book, **base, num_format=PCT, align="right", indent=1, shrink=True)
    extra = style(
        book, **base, font_color=SOFT, font_size=10, num_format=USD, align="right", indent=1, shrink=True
    )
    control = style(book, font_size=10, bold=True, align="right", indent=1, shrink=True)

    def valid(target, kind, start, end, tip):
        ws.data_validation(
            target,
            {
                "validate": kind,
                "criteria": "between",
                "minimum": start,
                "maximum": end,
                "input_message": tip,
                "error_message": tip,
                "error_title": "Check this entry",
            },
        )

    def shade(target, test, fg, bg):
        ws.conditional_format(
            target,
            {
                "type": "formula",
                "criteria": test,
                "format": book.add_format({"font_color": fg, "bg_color": bg}),
            },
        )

    ws.set_row(1, 37)
    ws.merge_range("B2:H2", "Who pays more?", title)
    ws.merge_range("I2:K2", data["service"], style(book, **entry, font_size=15))
    ws.merge_range(
        "B3:K3",
        "Compare monthly costs in USD for the same seats and usage. Edit the blue cells. See the Sources tab for scope.",
        lead,
    )
    for r in (4, 7, 17, 29):
        ws.set_row(r - 1, 7)
    ws.merge_range("B5:C5", "Earlier offer #", control)
    ws.merge_range("E5:F5", "Later offer #", control)
    ws.write_string("H5", "Flag from", control)
    ws.write_number(
        "I5",
        data["review_percent"],
        style(book, font_color=BLUE, bg_color=PAPER, align="center", bold=True, num_format='0"%"'),
    )
    valid("I5", "integer", 1, 100, "Whole percent, from 1 to 100. Type 10 for 10%.")
    for cell, n in (("D5", 1), ("G5", 2)):
        ws.write_number(cell, n, choice)
        valid(cell, "integer", 1, 8, "Enter the offer number from Price history, 1 to 8.")

    # Missing evidence deserves a reminder without blocking what-if calculations.
    def priced(cell):
        status = f"INDEX(K21:K28,{cell})"
        return f'OR({status}="Priced",{status}="Add source")'

    # Repeat the selected plan and date next to the controls. A row number alone is easy to misread.
    for cell, col, n in (("D5", "B6:D6", 0), ("G5", "E6:G6", 1)):
        term = data["terms"][n]
        ws.merge_range(col, "", lead)
        ws.write_formula(
            col[:2],
            f'=IFERROR(IF({priced(cell)},INDEX(D21:D28,{cell})&"  /  "&TEXT(INDEX(C21:C28,{cell}),"dd mmm yyyy"),"Check the offer"),"Check the offer")',
            lead,
            f"{term['plan']}  /  {datetime.fromisoformat(term['as_of']):%d %b %Y}",
        )
    ws.merge_range("H6:K6", "", lead)
    ws.write_formula(
        "H6",
        "=IFERROR(IF(AND(COUNT(D5,G5,I5)=3,TYPE(D5)=1,TYPE(G5)=1,TYPE(I5)=1,D5=INT(D5),G5=INT(G5),D5>=1,G5>=1,"
        f"{priced('D5')},{priced('G5')},INDEX(C21:C28,G5)>INDEX(C21:C28,D5),"
        'I5=INT(I5),I5>=1,I5<=100,LEN(TRIM(K5))>0),"Increases and cuts","Check offers or threshold"),"Check offers or threshold")',
        lead,
        "Increases and cuts",
    )
    shade("H6:K6", '=$H$6<>"Increases and cuts"', RED, "#FFEBDA")
    for j, item in enumerate(
        (
            "#",
            "Seats",
            "",
            "Earlier",
            "Later",
            "Change",
            "Change %",
            "Decision",
            "Old overage",
            "New overage",
        ),
        1,
    ):
        ws.write(7, j, item, header)
    ws.write_formula("D8", '=IF(K5="","Usage",K5)', header, data["unit"])
    valid("C9:C16", "integer", 1, 1_000_000, "Whole seats, 1 to 1,000,000.")
    valid("D9:D16", "integer", 0, 1_000_000, "Whole units per month, zero to 1,000,000.")

    def overage_formula(r, selector):
        # Test the original blank. INDEX can coerce a missing rate to zero.
        def item(col):
            return f"INDEX({col}$21:{col}$28,{selector})"

        inc, cost, size, cap = (item(c) for c in "GHIJ")
        return (
            f'=IFERROR(IF(COUNTA(C{r}:D{r})=0,"",IF(OR($H$6<>"Increases and cuts",'
            f"COUNT(C{r}:D{r})<>2,TYPE(C{r})<>1,TYPE(D{r})<>1,INT(C{r})<>C{r},INT(D{r})<>D{r},C{r}<1,D{r}<0,MAX(C{r}:D{r})>1000000),"
            f'"Check",IF(AND(NOT(ISBLANK({cap})),C{r}>{cap}),"Seat limit",'
            f'IF(D{r}<={inc},0,IF(ISBLANK({cost}),"Check rate",'
            f'ROUND(ROUNDUP((D{r}-{inc})/{size},0)*{cost},2)))))),"Check")'
        )

    def amount(r, selector, fee):
        return (
            f"=IFERROR(IF(ISNUMBER({fee}{r}),ROUND(INDEX(E$21:E$28,{selector})+"
            f'C{r}*INDEX(F$21:F$28,{selector})+{fee}{r},2),{fee}{r}),"Check")'
        )

    results = compare(data)["results"]
    for n, r in enumerate(ROWS, 1):
        sample = results[n - 1] if n <= len(results) else {}
        old, new, diff = (sample.get(k) for k in ("before_cents", "after_cents", "change_cents"))
        ws.write(r - 1, 1, n, quiet)
        ws.write(f"C{r}", sample.get("seats"), count)
        ws.write(f"D{r}", sample.get("units"), count)
        for j, (col, fee, selector, value) in enumerate((("E", "J", "$D$5", old), ("F", "K", "$G$5", new))):
            # Every profile in the fixed example fits both plans and has known prices.
            total = value / 100 if sample else ""
            usage = overage(data["terms"][j], sample["units"]) / 100 if sample else ""
            ws.write_formula(f"{fee}{r}", overage_formula(r, selector), extra, usage)
            ws.write_formula(f"{col}{r}", amount(r, selector, fee), rate, total)
        ws.write_formula(
            f"G{r}",
            f'=IF(COUNT(E{r}:F{r})=2,ROUND(F{r}-E{r},2),"")',
            change,
            diff / 100 if diff is not None else "",
        )
        ws.write_formula(
            f"H{r}",
            f'=IF(ISNUMBER(G{r}),IF(E{r}=0,IF(F{r}=0,0,"New fee"),G{r}/E{r}),"")',
            relative,
            diff / old if diff is not None and old else "",
        )
        ws.write_formula(
            f"I{r}",
            f'=IF(COUNTA(C{r}:D{r})=0,"",IF(NOT(ISNUMBER(G{r})),'
            f'IF(OR(E{r}="Seat limit",F{r}="Seat limit"),"Seat limit",IF(OR(E{r}="Check rate",F{r}="Check rate"),"Check rate","Check input")),'
            f'IF(AND(G{r}<>0,ABS(ROUND(G{r}*100,0))*100>=ROUND(E{r}*100,0)*$I$5),"Review","Quiet")))',
            answer,
            sample.get("decision", "").title(),
        )
    shade("G9:I16", '=AND($I9="Review",$G9>0)', RED, "#FCEBE3")
    shade("G9:I16", '=AND($I9="Review",$G9<0)', TEAL, PALE)
    shade("I9:I16", '=OR($I9="Check input",$I9="Check rate",$I9="Seat limit")', RED, "#FFEBDA")
    ws.merge_range("B18:F18", "Price history", sub)
    ws.merge_range("G18:K18", "Use monthly terms. Add the date and link on Sources.", lead)
    ws.write_string("J5", "Unit", control)
    ws.write_string("K5", data["unit"], text)
    ws.merge_range(
        "B19:K19",
        "Enter zeros where applicable. Each block starts after the included units, e.g. $15 per block of 100 GB, or $0.15 for 1 GB.",
        lead,
    )
    for j, col in enumerate(
        (
            "#",
            "Terms on",
            "Plan",
            "Base fee",
            "Per seat",
            "Included",
            "$ / block",
            "Units / block",
            "Max seats",
            "Inputs",
        ),
        1,
    ):
        ws.write(19, j, col, header)
    valid(
        "C21:C28",
        "date",
        datetime(1901, 1, 1),
        datetime(2199, 12, 31),
        "Date these terms apply to your example customer.",
    )
    valid("G21:G28", "integer", 0, 1_000_000, "Included units per workspace per month.")
    for col in ["E", "F", "H"]:
        valid(
            f"{col}21:{col}28",
            "decimal",
            0,
            10000,
            "US dollars, zero to 10,000 with up to two decimal places.",
        )
    valid("I21:I28", "integer", 1, 1_000_000, "Units purchased together. Use 1 for a per-unit price.")
    valid("J21:J28", "integer", 1, 1_000_000, "Enter a seat limit, or leave blank for unlimited.")
    for n, r in enumerate(HISTORY, 1):
        term = data["terms"][n - 1] if n <= len(data["terms"]) else {}
        ws.write(f"B{r}", n, quiet)
        ws.write(f"C{r}", datetime.fromisoformat(term["as_of"]) if term else None, dated)
        ws.write(f"D{r}", term.get("plan"), text)
        for col, field in (("G", "included"), ("I", "block_units"), ("J", "max_seats")):
            ws.write(f"{col}{r}", term.get(field), count)
        for col, field in (("E", "base_cents"), ("F", "seat_cents"), ("H", "block_cents")):
            value = term.get(field)
            ws.write(f"{col}{r}", value / 100 if value is not None else None, money)
        link = f"Sources!E{r - 10}"
        scope = f"Sources!C{r - 10}"
        checked = f"Sources!D{r - 10}"
        formula = (
            f'=IFERROR(IF(COUNTA(C{r}:J{r})=0,"",IF(AND(ISNUMBER(C{r}),C{r}>=DATE(1901,1,1),'
            f"C{r}<=DATE(2199,12,31),INT(C{r})=C{r},LEN(TRIM(D{r}))>0,COUNT(E{r}:G{r})=3,"
            f"TYPE(C{r})=1,ISTEXT(D{r}),TYPE(E{r})=1,TYPE(F{r})=1,TYPE(G{r})=1,OR(ISBLANK(H{r}),TYPE(H{r})=1),"
            f"MIN(E{r}:G{r})>=0,INT(G{r})=G{r},G{r}<=1000000,MAX(E{r}:F{r})<=10000,"
            f"TYPE(I{r})=1,I{r}=INT(I{r}),I{r}>=1,I{r}<=1000000,"
            f"OR(ISBLANK(J{r}),AND(TYPE(J{r})=1,J{r}=INT(J{r}),J{r}>=1,J{r}<=1000000)),"
            f"E{r}=ROUND(E{r},2),F{r}=ROUND(F{r},2),OR(ISBLANK(H{r}),AND(ISNUMBER(H{r}),"
            f"H{r}>=0,H{r}<=10000,H{r}=ROUND(H{r},2)))),"
            f'IF(AND(LEFT({link},8)="https://",LEN({link})>8,ISERROR(FIND(" ",{link})),'
            f"LEN(TRIM({scope}))>0,ISNUMBER({checked}),{checked}>=DATE(1901,1,1)),"
            '"Priced","Add source"),"Check")),"Check")'
        )
        ws.write_formula(f"K{r}", formula, quiet, "Priced" if term else "")
    shade("K21:K28", '=OR($K21="Check",$K21="Add source")', RED, "#FFEBDA")
    ws.merge_range(
        "B30:K30",
        "For per-unit pricing, enter 1 unit per block. Leave Max seats blank for unlimited seats, and $ / block blank for an unknown rate.",
        label,
    )
    ws.merge_range(
        "B31:K31",
        "Totals include the base fee, all seats and usage fees. Any part of an extra block costs the full price of that block.",
        lead,
    )
    ws.merge_range(
        "B32:K32",
        "Review uses the exact change before rounding the percentage. Going from free to paid always triggers review.",
        lead,
    )


def source_sheet(book, data):
    ws = page(book, "Sources", [12, 36, 171, 112, 338, 344, 12], "G", 24)
    title = style(book, font_name="Times New Roman", font_size=27)
    sub = style(book, font_name="Times New Roman", font_size=18)
    detail = style(book, font_color=SOFT, text_wrap=True)
    lead = style(book, text_wrap=True)
    top = style(book, font_size=10, bold=True, bottom=2, bottom_color=INK)
    divider = dict(bottom=1, bottom_color=RULE)
    editable = dict(**divider, font_size=10, bg_color=PAPER, font_color=BLUE)
    source = style(book, **editable, text_wrap=True)
    checked = style(book, **editable, num_format=DATE, align="center")
    number = style(book, **divider, font_size=10, font_color=SOFT, align="center")
    fixed = style(book, font_size=10, font_color=BLUE, underline=1)
    ws.set_row(1, 36)
    ws.merge_range("B2:H2", "Worked example · Render in 2026", title)
    story = [
        "The new plan removed seat fees and cut included traffic. At 425 GB a month, four members pay $9 more and six save $29. With five members, even one extra GB can flip the result.",
        "At 500 GB the old plan cost five members $95. At 501 GB it cost $110 because the first extra GB bought a block of 100. Pro charges by the GB, so the same increase takes the subtotal from $96.25 to $96.40.",
        "Compare full months on either side of the switch. Count only workspace fees and public internet traffic, with no discounts. Exclude compute, build minutes, domains, tax and all other charges.",
    ]
    for i, t in enumerate(story, 3):
        ws.set_row(i - 1, 35)
        ws.merge_range(f"B{i}:F{i}", t, lead if i == 3 else detail)
    ws.set_row(5, 25)
    ws.merge_range("B6:D6", "Render references", top)
    ws.write_url("E6", data["terms"][0]["usage_source"], fixed, "Old 100 GB blocks (archived)")
    ws.write_url("F6", data["terms"][1]["usage_source"], fixed, "How Render charges for outbound traffic")
    ws.set_row(6, 9)
    ws.merge_range("B8:F8", "Keep the evidence with each offer", sub)
    ws.merge_range(
        "B9:F9",
        "Use the same offer numbers as on Compare. Record who qualifies, the date you checked and the HTTPS link to the terms.",
        detail,
    )
    for i, text in enumerate(("#", "Applies to", "Checked", "Source", "What the evidence says"), 1):
        ws.write(9, i, text, top)
    notes = [
        "$19 per seat for up to 10 members. After 500 GB, each additional 100 GB block cost $15.",
        "$25 per workspace, with 25 GB included. Extra public internet traffic costs $0.15 per GB.",
    ]
    for i in range(8):
        r = 11 + i
        ws.set_row(r - 1, 39)
        ws.write(f"B{r}", i + 1, number)
        item = data["terms"][i] if i < len(data["terms"]) else {}
        ws.write(f"C{r}", item.get("applies_to"), source)
        ws.write(f"D{r}", datetime.fromisoformat(item["checked_on"]) if item else None, checked)
        ws.write(f"E{r}", item.get("source"), source)
        ws.write(f"F{r}", notes[i] if item else None, source)
    ws.set_row(18, 8)
    ws.merge_range("B20:F20", "Follow the next change", sub)
    for n, line in enumerate(
        [
            "For another competitor, save a copy and replace the blue inputs on both sheets. Keep the same sample customers when comparing offers. The Render example above stays here for reference.",
            "Add a row when a fee, allowance or billing block changes. Record the terms for that customer. On Compare, choose the two rows you want to compare. A blank source still allows a hypothetical calculation.",
            "Check terms outside the calculation. For example, Professional included 500 build minutes per member. Pro includes 1,000 per workspace. The domain allowance also changed.",
        ],
        21,
    ):
        ws.set_row(n - 1, 33)
        ws.merge_range(f"B{n}:F{n}", line, detail)
    ws.merge_range(
        "B24:D24",
        "Clear Signal    /    Example checked 29 Dec 2026",
        style(book, font_size=10, font_color=TEAL),
    )
    ws.write_url(
        "E24",
        "https://web.archive.org/web/20260723174008/https://render.com/docs/new-workspace-plans",
        fixed,
        "Migration table (archived)",
    )
    ws.write_url(
        "F24", "https://tryclearsignal.ai/agents", fixed, "Watch a public price change with your agent"
    )


def build(path):
    if path.suffix != ".xlsx" or path.exists():
        sys.exit("Choose a new .xlsx path.")
    # The workbook labels and source notes refer to this specific historical example.
    if (
        sha256(EXAMPLE.read_bytes()).hexdigest()
        != "580422cdb4d7b20028f6f469667f4e5a0d90c5b24d6487d70a0916af54b235b7"
    ):
        sys.exit("Restore the original render.json to rebuild the example. Use compare.py for other cases.")
    data = load()
    with xlsxwriter.Workbook(path, {"strings_to_urls": False, "strings_to_formulas": False}) as book:
        book.set_properties(
            {
                "title": "Competitor pricing tracker",
                "author": "Clear Signal",
                "comments": "Same customers, two offers. Monthly workspace and usage costs.",
                "created": datetime(2026, 12, 29),
            }
        )
        price_sheet(book, data)
        source_sheet(book, data)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: uv run workbook.py OUTPUT.xlsx")
    build(Path(sys.argv[1]))
