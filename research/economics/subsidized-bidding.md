---
status: active
created: 2026-12-31
---
# Subsidized Bidding — When Policy Pays People to Outbid Each Other
> *(thesis)* Government restricts what can be built, then uses tax and credit rules to help people bid for it. The help turns into price, and the higher price becomes the reason for more help. Australian housing is the specimen. Chris's position: take the incentives away and price moves back toward value.

**Source:** [Veritasium, "When the system makes things worse for everyone"](../../raw/videos/2026-12-31%20veritasium-australia-housing-u4XSH6x8Kd8.md) — <https://www.youtube.com/watch?v=u4XSH6x8Kd8>
**Links:** [Economics](./README.md), [Business Cycles](./business-cycles.md) (moral hazard), [Failure as Mandate](../philosophy/dynamics/failure-as-mandate.md), [EE — Australia ends negative gearing](../debates/ee-australia-negative-gearing.md) (the policy's mechanics and fact-check), [Positional Goods](./positional-goods.md) (manufactured scarcity), [The Supply Omission](./the-supply-omission.md), [Coordination Without a Coordinator](./coordination-without-a-coordinator.md), [Market Efficiency and Human Limits](./market-efficiency-and-human-limits.md), [r/g](./r-vs-g.md) (Chris's macro reading of housing)

## The claim

Chris, 2026-12-31:
> "All of this was govt interference by messing with tax rates to distort the market… a free market better represents value. If the government stayed completely out, things would normalize as the perverse incentives would go away."

## The mechanism

1. **Uneven tax treatment.** Rental losses come off wages taxed at up to 47%. Only half the gain on sale is taxed. A yearly loss becomes worth having.
2. **Capped supply.** When building can't respond, extra buying power mostly raises prices. An RBA paper put Sydney house prices [73% above marginal supply cost](https://www.rba.gov.au/publications/rdp/2018/2018-03/) in 2016. Its authors say prices would not fall that far without zoning, and the method is disputed.
3. **Price detaches from use.** The buyer is paying for the next sale, not the rent. The video's house sold for A$12.6M and rents for A$213k a year, a 1.7% yield.
4. **The patch feeds the problem.** Grants, 5%-deposit guarantees and shared equity help buyers pay more, so prices rise again.

Nobody planned the result. Each step was a sensible reply to an incentive, which is [coordination without a coordinator](./coordination-without-a-coordinator.md), except that here **there is a statute to repeal**.

## Tax or leverage?

The video's Alice buys a house with an 80% loan and ends 55% ahead of Bob, who buys shares with no loan. That is on paper, before tax on the sale, and it compares two things at once. Chris: *"we can leverage the investment side too, you can still buy on margin."* So give Bob a loan. The [tool](../../tools/negative-gearing-leverage.py) lists its assumptions; it matches the video's 55% gap but not its exact totals. This table assumes 4 points of the 9% share return arrive as dividends, taxed yearly:

| After 10 years, A$M after selling and paying tax | With the tax breaks | Without them, for anyone |
|---|---|---|
| Shares, no loan | 1.25 | 1.16 |
| Shares, 80% loan at 6% | 1.80 | 1.52 |
| House, 80% loan at 6% | 1.92 | 1.47 |
| Shares, 70% loan at 8% | 1.46 | 1.25 |
| House, 80% loan, 4% growth instead of 7% | 1.30 | 1.05 |

- **The loan explains most of the house's lead.** On equal terms, geared shares close about four-fifths of the gap. The exact ranking is not robust: with no dividends, geared shares win (2.18 to 1.94).
- **The breaks reward borrowing, not only housing.** Interest on loans for income-producing shares is also deductible against salary ([a financial planner's summary](https://hudsonfinancialplanning.com.au/resources/education-reports/negative-gearing-shares/); not checked with the tax office).
- **What houses get is a better loan:** a larger share of the price, at a lower rate, without margin calls. The model leaves margin calls out, which flatters the share rows: at 80% borrowed, a 20% fall wipes out the stake.
- **The 7% growth does the rest.** At 4%, the geared house barely beats shares bought with no loan, and without the breaks it loses to them.

**The capital gains break does most of the tax work.** Chris: *"the allowance for tax deduction on income isn't the problem… it was capital gains tax incentive that made it worthwhile."* The model agrees. For the geared house at 7% growth, after tax:

| Neither break | Deduction only | Half-tax on gains only | Both |
|---|---|---|---|
| 1.47 | 1.52 | 1.75 | 1.92 |

Alone, the deduction adds 0.05 and the discount 0.28; together they add 0.45. The deduction makes the wait affordable and the discount makes it pay. ("Without the deduction" here means losses are saved up and set against the later gain, as in the US.)

**Credit policy pushes the same way, but only against business.** Under [APRA's standard rules](https://handbook.apra.gov.au/standard/aps-112), a typical investor mortgage at 70–80% of the price carries a 45% risk weight, and loans in the government's Home Guarantee Scheme can get 35%. Commercial property is 70% or more. Margin loans are only 20%, so these rules don't explain why houses get better loans than shares do.

## Risk is the missing half of the price

Chris, 2026-12-31:
> "The way leverage is contained is by risk… someone loses their fortune by overleveraging their stock investments, no one bats an eye, but someone is overleveraged in a dropping housing market and all of a sudden it's a problem and government MUST do something about it. We can only properly price investments if we include all risk and keep the market free."

Loss is what stops people borrowing too much. If buyers expect a rescue, they will pay more than the asset is worth to someone bearing the whole risk. That expectation is a subsidy too, and it appears in no budget. It is the [moral hazard](./business-cycles.md#moral-hazard) argument applied to households, and each rescue becomes the [case for the next one](../philosophy/dynamics/failure-as-mandate.md).

**Where the comparison strains:**
- **Stocks get rescued as well,** when enough voters or banks are exposed. The better predictor may be *how many people are exposed*, not which asset it is. Housing qualifies because so many own it with borrowed money.
- **A house is also somewhere to live.** That explains the sympathy. It justifies helping a family find shelter, not protecting the price of an investment.

## Cobra effect

A cobra effect is an incentive that worsens the problem it was meant to fix. Two parts of this case differ:
- **Buyer help is the clean example.** Grants and guarantees sold as affordability raise the price of the thing they help people afford.
- **The tax breaks are closer to a side effect.** They were defended as support for rental supply, and what they mainly did was reward holding a loss-making asset.

**The exemption for your own home does it too.** Australia taxes none of the gain, so extra equity is best kept in a bigger house. The US had a stronger version until 1997: gains were deferred only if you [bought a home of equal or greater value](https://nationalaglawcenter.org/wp-content/uploads/assets/bibarticles/klein_requiem.pdf) (section 1034). It is now a capped exclusion of $250,000, or $500,000 for couples. Chris's root cause: a zero rate only distorts **because it sits beside high rates on everything else**. The wider the gap between rates, the more it pays to move money across it.

## Did levelling the field drop prices?

Partly. The October [EE review](../debates/ee-australia-negative-gearing.md) concluded that rates explained the fall. Newer data gives the tax change a real share.

| Evidence | Points to |
|---|---|
| Prices peaked and began falling before the 12 May budget | Rates |
| Five rate rises in 2026, to 4.85% | Rates |
| Loans to owner-occupiers fell about as much as in past tightenings; **loans to investors fell more than in those episodes** ([RBA minutes, December](https://www.rba.gov.au/monetary-policy/rba-board-minutes/2026/2026-12-08.html)) | **Tax change** |
| Investor lending down about 44% from its late-2025 peak; values 8.5% below peak, the largest downturn in records going back to the mid-1980s ([Cotality](https://discover.cotality.com/hubfs/Article-Reports/COTALITY%20HVI%20DEC%202026%20FINAL.pdf)) | Both |
| Estimated price effect of the tax change: just under 5% over time ([CBA](https://www.commbank.com.au/articles/newsroom/2026/06/housing-market-faces-multiple-headwinds-as-price-outlook-downgraded.html)); up to 2% for a different 2016 package ([Grattan](https://grattan.edu.au/wp-content/uploads/2016/04/872-Hot-Property.pdf)) | A modest share, though these are long-run estimates and the 8.5% is a raw fall |

The owner-occupier row is the most useful, but it is **suggestive, not a controlled comparison**. Both groups faced the same rate rises, and only investors faced the tax change. Against that: the RBA's window (February to October) opens before the budget, investor lending was falling from an unusual high, first-home buyers had their own government support, and investors leaving may itself have helped owner-occupiers buy. CBA's wording fits: the changes "accelerated a slowdown that was already underway."

## How overvalued, and by what?

The video's on-screen table (15:18) gives overvaluation "relative to long-term price and rent ratios":

| | Houses | Units (apartments) |
|---|---|---|
| Sydney | 41% | 1% |
| Melbourne | 24% | −1% |
| Brisbane | 61% | 35% |
| Capital city average | **38%** | **8%** |

- **The distortion is large, as Chris says.** Houses 38% too high would need to fall about 28% to get back to their long-term ratios.
- **The units column points at land.** The same tax breaks cover both. If they were the main cause, units should be badly overvalued too. In Sydney and Melbourne they aren't, though in Brisbane and Adelaide (35% each) and Canberra (31%, above its houses) they are. What differs is supply: units can be stacked, while houses need land that zoning rations. That is a clue, not proof; units and houses also differ in who buys them and how much gain they expect.
- **The fall so far is about 10%, not 30%.** The video's price chart (18:08) shows capital cities down about 10% after eight months, with a *forecast* low near 19%. The 30% on screen (18:19) is the fall in **investor loans** in the September quarter (30.6%).

## Limits of the claim

- **This was not government leaving.** The reform limits loss deductions on established homes, spares new builds and existing owners, and replaces the half-tax discount with an inflation-based one plus a 30% minimum tax ([budget](https://budget.gov.au/content/04-tax-reform.htm)). It tests *shrinking two subsidies*, not a free market.
- **The 40% is a gap from history, not a measure of the tax breaks.** See the next section.
- **"Normal" depends on what is left in place.** End the tax breaks and keep the zoning, and price settles at the value of a *restricted* supply.
- **Is a deduction interference?** Deducting a loss is ordinary; deducting it without limit against wages is not, since most countries restrict that. The larger mismatch is full deduction of losses with half tax on gains. High wage tax is what makes the loss valuable.
- **Free markets misprice too.** Leverage and expected gains can drive a [boom without a tax break](./business-cycles.md). A falling price doesn't by itself show it is now nearer to value; rent yield is a better gauge.

## Open Questions

- **Which interference matters most: tax, credit or zoning?** The houses-versus-units gap above leans toward supply. Chris has leaned toward [macro causes over zoning](./r-vs-g.md). A comparison of cities with the same tax and credit rules but different zoning would help separate them.
- **What happens on 1 July 2027?** If investors have already reacted, little should change when the rules start.
- **What predicts a rescue: the asset, or the number of voters exposed?** Compare government responses to stock, crypto, farm and housing losses of similar size.
- **Do rents rise as investors leave?** Annual rent growth was 4.7% and easing in November 2026, while Sydney and Melbourne were almost flat.

**Fresh-reader check, 2026-12-31:** eight findings, all accepted and corrected. The main ones: "geared shares beat the house" depended on ignoring dividends, the bank capital comparison was wrong, and the investor comparison was called controlled when it isn't. The risk, cobra, capital gains and overvaluation sections were added afterwards and have not had a fresh reader.

## Tags
[economics](../../tags/economics.md), [politics](../../tags/politics.md)
