# SaaS competitor pricing tracker

[Download the Excel template](https://raw.githubusercontent.com/BatuhanUsluel/competitor-pricing-tracker/main/competitor-pricing-tracker.xlsx) · [Use JSON and Python](#compare-offers-in-an-agent)

Did Render get cheaper when it dropped seat fees? At 425 GB a month, a team of four **pays $9 more** for its workspace and traffic. A team of six **saves $29**.

Enter rates by hand and compare the cost for the same customers over time. The workbook and Python example both run offline.

[How to monitor competitor pricing without false alerts](review.md) walks through five real alerts. One changed what buyers got. None justified a list price edit.

[Copy the weekly competitor pricing summary](review.md#weekly-competitor-pricing-summary) for your next sales meeting.

## Why one extra GB can change the answer

[Render Professional](https://web.archive.org/web/20260422020006/https://render.com/pricing) cost $19 per member for up to ten members and included 500 GB. Go one GB over and you bought a [full 100 GB block for $15](https://web.archive.org/web/20260406123337/https://render.com/docs/outbound-bandwidth).

[Pro](https://render.com/blog/better-pricing-for-fast-growing-teams) costs $25 per workspace and includes 25 GB. Each additional GB sent over the [public internet](https://render.com/docs/outbound-bandwidth) costs $0.15.

| Members | Monthly traffic | Professional | Pro | Difference |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 425 GB | $76 | $85 | **+$9** |
| 6 | 425 GB | $114 | $85 | **−$29** |
| 2 | 125 GB | $38 | $40 | +$2 |
| 2 | 25 GB | $38 | $25 | −$13 |
| 5 | 500 GB | $95 | $96.25 | **+$1.25** |
| 5 | 501 GB | $110 | $96.40 | **−$13.60** |

For five members at 500 GB, Pro costs $1.25 more. At 501 GB it saves $13.60. That extra GB would have cost $15 on the old plan.

For an active four-member workspace the plans tie at 365 GB. Below that, Pro costs less. Across the same two charges, one active member pays more and active teams of six to ten save. Professional waived seat fees in months with no services or activity.

These full-month subtotals assume active workspaces, a payment method and only public internet traffic. They exclude compute, builds, domains, taxes and discounts. [Build minutes and domains changed too](https://web.archive.org/web/20260723174008/https://render.com/docs/new-workspace-plans). Professional included 500 build minutes per member. Pro includes 1,000 per workspace.

[The rollout](https://render.com/blog/better-pricing-for-fast-growing-teams) started April 23, 2026. Remaining Professional workspaces moved to Pro on August 1. Terms checked December 29, 2026.

## Track the next pricing change

1. Save one copy per competitor. Replace the blue cells on both sheets. On **Compare**, enter up to eight fixed customer profiles.
2. Give each offer a dated row in **Price history**. Match the row number on **Sources** to record the link, who qualifies and when you checked.
3. Select two row numbers. The default flags changes of at least 10% in either direction. Going from free to paid always triggers review.

Use monthly rates, whole seats and one allowance. Enter 1 unit per block for per-unit prices. Leave Max seats blank if unlimited. Minimum commitments, multiple tiers and discounts need separate calculations.

## Compare offers in an agent

Run `python3 compare.py` with Python 3.10+. It reads [render.json](render.json) and prints the monthly change in cents for the latest two offers. No dependencies or network calls.

Copy the file and run `python3 compare.py my-plan.json`. List offers in date order with an HTTPS source each. Set `max_seats` to `null` for unlimited seats. Use `null` for an unknown `block_cents` or leave the price blank in Excel. Both tools flag missing rates and seat limits when they affect a comparison.

Your agent can [watch a public change with Clear Signal](https://tryclearsignal.ai/agents) and keep usage data local. Our team checks sources by hand. The agent reads matches from a private feed.

> Tell me if Render changes the Pro fee, outbound traffic allowance or price per extra GB over the public internet. Skip compute discounts and private link rates.

Check the link and effective date yourself. The workbook reminds you to add a source. Neither tool verifies what it says.

---

[Tests](test_compare.py) run with `python3 -m unittest`. Rebuild the original workbook with `uv run workbook.py copy.xlsx`. The file contains no macros or data connections.

You may copy and adapt these files for your own team and agents.
