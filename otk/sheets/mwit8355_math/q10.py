"""ข้อ 10 — the T-shirt 250 less 30% is 175, so the backpack costs 560 − 175 = 385 of 700: a 45% discount.

The answer is the backpack's discount in percent. ``check`` tries whole percentages.
"""

PARAMS = {"shirt": 250, "bag": 700, "d1": 30, "total": 560}
ANSWER = 45.0
VARIANTS = [{"total": 525}, {"d1": 20, "total": 620}, {"bag": 500, "total": 425}]
TOL = 1e-9


def solve(shirt=250, bag=700, d1=30, total=560):
    return (1 - (total - shirt * (100 - d1) / 100) / bag) * 100


def check(shirt=250, bag=700, d1=30, total=560):
    hits = [d for d in range(101) if shirt * (100 - d1) + bag * (100 - d) == 100 * total]
    return float(hits[0]) if hits else None
