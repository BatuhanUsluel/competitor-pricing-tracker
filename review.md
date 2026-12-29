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

## Next week’s check

1. Save a dated copy of each row with its source, plan name, region, currency, billing term, eligibility, unit and allowance.
2. Compare the same buyer’s terms across pricing pages, plan tables and release notes. Count a smaller allowance at the same price. If labels vanish or a page fails, keep the old row and flag it for review.
3. Verify the change against a dated announcement or two dated copies for the same buyer. Record the effective date separately. Fill old gaps quietly.
4. Record which change you sent. Skip repeat links. Recheck scheduled changes when due and send a correction if a vendor reverses course.

[Calculate the difference on a customer’s bill](README.md#track-the-next-pricing-change) · [Give the next check to an agent](README.md#compare-offers-in-an-agent)
