"""ข้อ 20 — x > 0: x² + 5x − 6 ≥ 0 and x² − x − 6 ≤ 0 give 1, 2, 3; x < 0 gives −6, …, −2: 8 numbers.

``check`` puts whole numbers into the inequality as printed."""
from fractions import Fraction

PARAMS = {'lo': -5, 'hi': 1, 'c': 6}
ANSWER = 8
VARIANTS = [{'lo': -1}, {'hi': 5}]


def solve(lo=-5, hi=1, c=6):
    def fits(x):
        low, high = x * x - lo * x - c, x * x - hi * x - c
        return low >= 0 >= high if x > 0 else low <= 0 <= high
    return sum(fits(x) for x in range(-30, 31) if x)


def check(lo=-5, hi=1, c=6):
    return sum(lo <= Fraction(x * x - c, x) <= hi for x in range(-200, 201) if x)
