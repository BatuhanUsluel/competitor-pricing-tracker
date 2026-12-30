# How to monitor competitor pricing without false alerts

On December 21, 2026, two snapshots of Intercom’s pricing page showed **$65 at [08:27 UTC](https://web.archive.org/web/20261221082722/https://www.intercom.com/pricing)** and **$30 at [16:31 UTC](https://web.archive.org/web/20261221163156/https://www.intercom.com/pricing)**. Should you tell Sales the price dropped?

Both figures described the Early Stage startup program. Neither told us what a regular seat cost.

**Track what the same buyer pays and gets.** We reviewed all [five pages flagged](https://github.com/frenchleg/saas-pricing-mcp/issues/9) for the week ending December 28. For a US comparison of self-serve plans and optional subscriptions, none of the alerts justified a list price edit. We’d send one message.

> Vercel [added GLM 5.4 to Token Pass](https://vercel.com/changelog/glm-5-4-from-z-ai-is-now-available-on-vercel-token-pass) on December 24. Add the model to both tiers. Keep the monthly fees at $5 and $20 per team.

Skip this update if you only compare base plans.

## Why a $75 alert calls for two edits

The $75 on Vercel’s page describes how much GLM 5.4 usage a $5 subscription covers. Both figures below assume you spend the [entire shared allowance](https://vercel.com/docs/ai-gateway/token-pass) on that model.

| Plan | Monthly team fee | Monthly GLM 5.4 usage at list prices | Five-hour limit |
| --- | ---: | ---: | --- |
| Token Pass | $5 | $75 | 20% of the monthly allowance |
| Token Pass Plus | $20 | $150 | None |

The [weekly check](https://github.com/frenchleg/saas-pricing-mcp/blob/2e4cc2d8fc9b20d4d5df0ebc0abd1ec396075f24/data/fingerprints.json) picked up $75 but missed $150. The announcement gives both amounts. [Vercel’s terms](https://vercel.com/docs/ai-gateway/token-pass#terms) say model changes take effect at the next billing period for existing subscribers.

## Four alerts that can wait

**Intercom.** If you track the number alone, you’ll count three price changes in five weeks.

| Weekly check | [Nov 30](https://github.com/frenchleg/saas-pricing-mcp/blob/adf8538a9a1d75e7a07fd218efb3a88d4e41c6f0/data/fingerprints.json) | [Dec 7](https://github.com/frenchleg/saas-pricing-mcp/blob/303b5a89d5fcba610b07dd7c8477004a696c34f9/data/fingerprints.json) | [Dec 14](https://github.com/frenchleg/saas-pricing-mcp/blob/ccfebac911448c4ff0c7cafc53ef373a98a672ae/data/fingerprints.json) | [Dec 21](https://github.com/frenchleg/saas-pricing-mcp/blob/ac8b8c63df8e953a8108f8e42f72b2dac29e9a9f/data/fingerprints.json) | [Dec 28](https://github.com/frenchleg/saas-pricing-mcp/blob/2e4cc2d8fc9b20d4d5df0ebc0abd1ec396075f24/data/fingerprints.json) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Intercom | $30 | $65 | $65 | $30 | $65 |

Intercom documents both first-year offers, [one at $30](https://www.intercom.com/help/en/articles/18297256-early-stage-program-30-per-month-in-year-1-96-off) and [one at $65](https://www.intercom.com/help/en/articles/15359850-early-stage-program). An [archived copy](https://web.archive.org/web/20261228071229/https://www.intercom.com/pricing) showed $30 just 31 minutes before the December 28 check began.

**Render.** The $15 matches a [one-time holiday credit](https://render.com/blog/git-push-into-2027) for new or free workspaces. The [old price for an extra 100 GB](README.md#why-one-extra-gb-can-change-the-answer) was also $15. Keep the bandwidth rate.

**Framer.** Nine euro amounts appeared. [Framer’s pricing page](https://www.framer.com/pricing) contains $10 and €10 for Basic, $30 and €30 for Pro, billed yearly. Keep the USD rows.

**Google Workspace.** The [annual rates](https://knowledge.workspace.google.com/admin/billing/compare-flexible-and-annual-fixed-term-payment-plans) are $7 and $14 per user per month for Business Starter and Standard. The new amounts fit [introductory offers](https://workspace.google.com/pricing). Take 20% off Starter and you get $5.60. Take 30% off Standard and you get $9.80. The previous $3.50 is half the Starter rate.

The check [kept amounts without labels](https://github.com/frenchleg/saas-pricing-mcp/blob/2e4cc2d8fc9b20d4d5df0ebc0abd1ec396075f24/scripts/check-pages.mjs#L41-L48). We’d need the text from those exact visits to know which offers caused the alerts.

## The change a price alert can miss

Which Intercom plan should you recommend if a buyer needs single sign-on? The [December 3 table](https://web.archive.org/web/20261203211451/https://www.intercom.com/help/en/articles/9061614-fin-and-intercom-plans-explained) showed it only on Expert. The [December 18 revision](https://www.intercom.com/help/en/articles/9061614-fin-and-intercom-plans-explained) includes it on Essential and Advanced too. [Intercom confirms SAML support on every plan](https://www.intercom.com/help/en/articles/3974587-integrate-with-an-identity-provider-and-log-in-with-saml-sso).

Correct those two cells if needed. The evidence predates this week and doesn’t establish the exact rollout date.

## Weekly competitor pricing summary

What sentence should Sales stop using? Start there. Keep the proof in the same document you’ll open next week.

### An old link with new advice

Microsoft edited a January announcement about Power Apps per app. The opening sentence still said new customers couldn’t buy it. Farther down, Microsoft clarified an exception for its Cloud Solution Provider (CSP) channel.

| Evidence | Who the paragraph covers | What they can do |
| --- | --- | --- |
| [February 14 copy, in Jukka Niiranen’s comparison](https://licensing.guide/csp-exception-for-power-apps-per-app-eos/) | “Existing CSP customers” | “use and renew” |
| [Microsoft’s clarification dated March 6](https://www.microsoft.com/en-us/licensing/news/power-app-per-app-end-of-sale) | “Existing and new CSP customers” | “purchase, use, and renew” |

[Niiranen revised his January advice on March 17](https://licensing.guide/what-should-power-apps-per-app-customers-do-now/). Microsoft says it never intended to withdraw the license from this channel. March 6 is the date of the clarification.

**What we’d send on March 26**

> Remove “new customers can’t buy Power Apps per app” from our comparison. New buyers qualify through a CSP partner. [Microsoft says the license fell off partner price lists by mistake](https://learn.microsoft.com/en-us/partner-center/announcements/2026-march#power-apps-per-app-sku-returning-to-csp-price-list-in-early-april). Check with the reseller before quoting a start date.

**What to hold.** Microsoft expected the listing back in early April. Keep availability unconfirmed until the reseller reports back. Leave the price alone.

**April 21 follow-up.** [Pax8 confirmed availability in its Asia Pacific update](https://www.pax8.com/blog/pax8-and-microsoft-updates-for-april-2026-apac/). Update that entry. Other resellers still need checking.

### Reuse this for each claim

```text
Replace “[old line]” with “[what Sales can say]” for [buyer and channel].
Link to [source]. Confirm [open question] before quoting [price or date].

Before   [date seen, link, exact words including exceptions]
Now      [date seen, link, exact words including exceptions]
Impact   [same usage, old bill → new bill, or what the buyer gets]
Timing   [effective date, expected availability, confirmation if any]
Shared   [who saw which wording and when, or draft only]
Next     [source and date to recheck]
```

## Next week’s check

1. Reopen sources behind claims you’ve shared, even if the URL hasn’t changed. Save the shortest quote that proves each claim, including exceptions. Use **What the evidence says** on the workbook’s Sources sheet.
2. Compare the same plan, region, currency, billing period and usage. Check dated announcements or compare two dated copies. A missing price means you need to check again.
3. Skip repeat announcements. If advice changed, compare what the rep actually sent with the terms on that date. If either is missing, say which one you can’t verify.

[Calculate the difference on a customer’s bill](README.md#track-the-next-pricing-change) · [Give the next check to an agent](README.md#compare-offers-in-an-agent)
