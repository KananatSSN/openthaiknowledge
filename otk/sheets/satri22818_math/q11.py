"""ข้อ 11 — green is 10% = 120; selling s leaves 120 − s = 4% of 1200 − s, so s = 75.

The answer is the green pencils sold. ``check`` sells one at a time."""

from fractions import Fraction

PARAMS = {'n': 1200, 'blue': 55, 'red': 35, 'after': 4}
ANSWER = 75
VARIANTS = [{'red': 25}, {'blue': 40, 'red': 40}, {'n': 2400}]


def solve(n=1200, blue=55, red=35, after=4):
    g = Fraction(n * (100 - blue - red), 100)
    s = (100 * g - after * n) / (100 - after)
    return int(s) if s.denominator == 1 else float(s)


def check(n=1200, blue=55, red=35, after=4):
    g = n * (100 - blue - red) // 100
    s = 0
    while (g - s) * 100 > after * (n - s):
        s += 1
    return s if (g - s) * 100 == after * (n - s) else None
