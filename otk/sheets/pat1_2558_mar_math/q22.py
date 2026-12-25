"""ข้อ 22 — x + y ≤ 150, 200x + 300y ≤ 40,000 and 10x + 12.5y ≤ 1,850. The profit 1,500x + 2,000y is greatest at (50, 100):
275,000 baht.

The answer is (cassava, pineapple, profit). ``check`` gives cassava each whole number of rai and pineapple all it can
take."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'profit': (1500, 2000), 'money': 40000, 'hours': 1850}
ANSWER = (50, 100, 275000)
VARIANTS = [{'profit': (2500, 2000)}, {'money': 38000}, {'hours': 1700}]


def solve(profit, money, hours):
    rows = ((1, 1, 150), (200, 300, money), (20, 25, 2 * hours), (-1, 0, 0), (0, -1, 0))
    best = None
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        den = a * e - b * d
        if den:
            x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
            if all(p * x + q * y <= r for p, q, r in rows):
                best = max(best or (0,), (profit[0] * x + profit[1] * y, x, y))
    return best[1], best[2], best[0]


def check(profit, money, hours):
    best = (0, 0, 0)
    for x in range(151):
        y = min(Fraction(150 - x), Fraction(money - 200 * x, 300), Fraction(2 * (hours - 10 * x), 25))
        if y >= 0:
            best = max(best, (profit[0] * x + profit[1] * y, x, y))
    return best[1], best[2], best[0]
