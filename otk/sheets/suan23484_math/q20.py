"""ข้อ 20 — savings are 18% of 6,000 = 1,080 a month; January 2568 to January 2569 is 13 months, 14,040 baht, 960 short of 15,000.

The answer is savings − price (negative means short). The months are counted inclusively (12 months gives −2,040, choice 2).
``check`` saves month by month."""

from fractions import Fraction

PARAMS = {'pocket': 6000, 'spend': (55, 15, 12), 'months': 13, 'price': 15000}
ANSWER = -960
VARIANTS = [{'months': 12}, {'price': 12000}, {'spend': (50, 15, 12)}]
NOTE = 'January 2568 to January 2569 is counted as 13 months.'


def solve(pocket=6000, spend=(55, 15, 12), months=13, price=15000):
    v = Fraction(pocket * (100 - sum(spend)), 100) * months - price
    return int(v) if v.denominator == 1 else float(v)


def check(pocket=6000, spend=(55, 15, 12), months=13, price=15000):
    t = 0.0
    for _ in range(months):
        t += pocket - sum(pocket * p / 100 for p in spend)
    v = t - price
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
