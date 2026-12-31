#!/usr/bin/env python3
"""
negative-gearing-leverage.py — how much of a landlord's edge is tax, how much is leverage?

Rebuilds the Alice (house) vs Bob (shares) example from Veritasium's Australian housing video
(u4XSH6x8Kd8, 7:30-9:08), then gives Bob the same loan. Backs research/economics/subsidized-bidding.md.

FROM THE VIDEO: $300k income, $150k spending, both rising with inflation; $340k start; $1.7M house;
  house +7%/yr, shares +9%/yr in total; 10 years; spare cash goes into shares.
MY ASSUMPTIONS (the video doesn't give them): 6% interest, interest-only; 3% gross yield; costs 0.8% of
  value; 2.5% inflation; `div` is the part of the 9% paid as dividends and taxed yearly (no franking credits); no margin calls, stamp duty or selling
  costs. Brackets are 2025-26 residents' rates plus 2% Medicare, indexed to inflation.

  py -3 tools/negative-gearing-leverage.py            # the table
  py -3 tools/negative-gearing-leverage.py --check    # tests
"""
import sys

START, INCOME, SPEND, INFL, YEARS, SHARES = 340e3, 300e3, 150e3, .025, 10, .09
BRACKETS = ((18200, 45000, .16), (45000, 135000, .30), (135000, 190000, .37), (190000, 9e99, .45))


def tax(y):
    y = max(y, 0)
    return .02 * y + sum(max(0, min(y, hi) - lo) * r for lo, hi, r in BRACKETS)


def run(lvr=0.0, rate=.06, growth=SHARES, rent=0.0, cost=0.0, gearing=True, discount=.5, div=0.0, shares=False):
    """Return (net worth on paper, net worth after selling everything and paying tax)."""
    price = START / (1 - lvr)
    loan, value = price * lvr, price
    side = basis = carried = 0.0
    for t in range(YEARS):
        k = (1 + INFL) ** t
        net = rent * price * k - rate * loan - cost * value + (div * value if shares else 0)
        side_div = div * side
        if gearing:                       # losses offset wages
            taxable = INCOME * k + side_div + net
        else:                             # losses quarantined and carried forward
            x = net - carried
            carried = max(0, -x)
            taxable = INCOME * k + side_div + max(0, x)
        cash = (INCOME - SPEND) * k + net + side_div - tax(taxable / k) * k
        side = side * (1 + SHARES - div) + cash
        basis += cash
        value *= 1 + growth - (div if shares else 0)
    paper = value - loan + side
    k = (1 + INFL) ** YEARS
    gain = (max(0, value - price - carried) + max(0, side - basis)) * (1 - discount)
    return paper, paper - (tax(INCOME + gain / k) - tax(INCOME)) * k


HOUSE = dict(lvr=.8, growth=.07, rent=.03, cost=.008)
NONE = dict(gearing=False, discount=0)


def check():
    assert abs(tax(190000) - (51638 + 3800)) < 1, "ATO 2025-26 table: $51,638 at $190k, plus Medicare"
    assert run(lvr=0) == run(lvr=0, rate=.99), "with no loan the interest rate must not matter"
    a, b = run(**HOUSE)[0], run()[0]
    assert run(lvr=0, shares=True, div=.04)[1] < run()[1], "yearly tax on dividends must cost something"
    assert abs(a / b - 1.55) < .02, "video: Alice ends 55% ahead on paper"
    assert run(**HOUSE)[1] > run(**HOUSE, **NONE)[1], "removing tax breaks must cost Alice"
    print("5 checks passed")


if __name__ == "__main__":
    if "--check" in sys.argv:
        check()
        sys.exit()
    print(f"{'A$M after 10 years':30s}{'dividend':>9s}{'breaks: paper':>15s}{'after tax':>11s}{'none: paper':>14s}{'after tax':>11s}")
    for div in (0, .02, .04):
        rows = [("Shares, no loan", dict(shares=True)), ("House, 80% loan at 6%", HOUSE),
                ("House, 80% loan, 4% growth", {**HOUSE, "growth": .04}),
                ("Shares, 80% loan at 6%", dict(lvr=.8, shares=True)),
                ("Shares, 70% loan at 8%", dict(lvr=.7, rate=.08, shares=True))]
        for name, kw in rows:
            p, q = run(**kw, div=div)
            r, s = run(**kw, **NONE, div=div)
            print(f"{name:30s}{div:9.0%}{p/1e6:15.2f}{q/1e6:11.2f}{r/1e6:14.2f}{s/1e6:11.2f}")
    print("\nGeared house, 7% growth, 4% dividends, A$M after tax, by which break applies:")
    for name, kw in (("neither", NONE), ("deduction only", dict(discount=0)),
                     ("half-tax on gains only", dict(gearing=False)), ("both", {})):
        print(f"  {name:24s}{run(**HOUSE, **kw, div=.04)[1]/1e6:.2f}")
