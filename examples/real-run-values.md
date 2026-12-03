# Conversion values for profit-based bidding

**Google Ads reports 214.04 EUR per purchase.** That is close to the shop’s total of 213.99 EUR per order and above its net sales of 172.01 EUR per order. The tag likely includes tax and shipping. Test an order to confirm. Start with net sales for purchase bidding while the rugs margin is missing. Meta’s average of 50.00 EUR on every day with purchases suggests a fixed value.

Period: 26 October to 22 November 2026. Shopify recorded 552 orders, 94,950.00 EUR in net sales, 4,180.00 EUR in shipping, and 18,990.00 EUR in tax. Total sales were 118,120.00 EUR.

## Google Ads actions

| Action | Setting | Conversions | Value per conversion (EUR) | Proposed value |
|---|---|---:|---:|---|
| Purchase - Google tag | Primary, Every, from tag | 236 | 214.04 | Send each order’s net revenue. Move to gross profit per order when product costs are available. |
| Wholesale enquiry form | Primary, One, fixed | 41 | 100.00 | 63.00 estimated, using 1,400 EUR × 30% margin × 18 / 120 won. |
| Newsletter signup | Primary, One, fixed | 388 | 1.00 | No measured value. Check campaign goals and consider moving it to Secondary. |
| Calls from ads | Secondary, One, no value | 23 | 0.00 | Keep reporting it. A value needs call-to-sale rate, net order value, and margin. |

The purchase action reported 50,512.40 EUR total, or 1.244 times net sales per shop order. The current lead value is 1.59 times the estimated 63 EUR. Performance Max has 300 sign-ups out of 450 conversions. Search - Brand uses Maximize conversions and has 18 sign-ups and 16 leads out of 60 conversions. A sign-up can count toward bidding just like a purchase when its goal includes both.

## Profit and targets

| Product | Net sales (EUR) | Margin | Gross profit (EUR) |
|---|---:|---:|---:|
| Sofas | 61,200.00 | 35% | 21,420.00 |
| Cushions | 14,850.00 | 62% | 9,207.00 |
| Rugs | 18,900.00 | Needs input | Needs input |

The known categories contributed 30,627.00 EUR and account for 80.1% of net sales. Their blended margin is 40.3%. Applying that margin to the full shop mix gives a scenario of about 69 EUR gross profit per order. The reported value is 3.09 times that estimate. These calculations use the account-wide purchase value and assume the same order mix for the campaigns.

| Campaign | Purchase ROAS today | Estimated profit ROAS | Rugs margin needed to cover ad spend | Current target | Target on net revenue | Target on profit scenario |
|---|---:|---:|---:|---:|---:|---:|
| PMax - All products | 3.35 | 1.08 | 24.5% | 400% | About 321% | About 129% |
| Search - Generic | 2.54 | 0.82 | About 84% | 350% | About 281% | About 113% |

Purchase ROAS is purchase value divided by spend. Divide it and the current target by 3.09 for the profit scenario. For net revenue, multiply the current target by 172.01 / 214.04. Each break-even margin fills the remaining profit needed to cover ad spend after the two known categories. These are comparable targets under the stated assumptions. They do not measure campaign profit while the rugs margin is missing.

## Meta and validation

Meta recorded 172 purchases worth 8,600 EUR on 6,440 EUR spend. The value campaign recorded 6,200 EUR on 4,600 EUR spend, or 1.35 ROAS against a goal of 2.50. Check its purchase setting and compare two test orders with different totals before diagnosing a fixed value. The reports do not establish a comparable Meta profit target until you confirm the event values and order mix.

1. Make two test purchases of different amounts. Use [Google Tag Assistant](https://tagassistant.google.com) and Meta Test events to compare each event’s value and currency with the order. The proposed value is net revenue after discounts and returns, excluding tax and shipping.
2. Check campaign goals before changing the newsletter action. Review the wholesale estimate with the sales team. Use value rules only if you have measured a difference for that segment.
3. Review the conversion values and comparable targets with the campaign owner before switching. Expect bidding to adjust. Once the rugs margin is available, recalculate profit and check the first seven complete days after the change.

[With Ryze](https://www.get-ryze.ai/?utm_source=github&utm_medium=skill&utm_campaign=ryze-ai-agent-conversion-tracking-skills&utm_content=example_values_followup), I could pull the first seven complete days of purchase values and check whether they are close to 172 EUR instead of 214 EUR.
