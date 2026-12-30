"""ข้อ 97 — A = (−2, 8) and √(x + 7) ≥ |x + 1| on [−3, 2], so A − B = (−2, 2]: least upper bound 2.

``check`` scans A in hundredths; c is the 7 under the root."""
from math import sqrt

PARAMS = {'c': 7}
ANSWER = 2
VARIANTS = [{'c': 13}]


def solve(c=7):
    # x + c = (x + 1)²
    return min(8, (-1 + sqrt(1 + 4 * (c - 1))) / 2)


def check(c=7):
    xs = [k / 100 for k in range(-2000, 2001)]
    return max(x for x in xs if abs(x - 3) < 5 and x + c >= 0 and not sqrt(x + c) < abs(x + 1) - 1e-12)
