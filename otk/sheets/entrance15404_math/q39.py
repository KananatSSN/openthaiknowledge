"""ข้อ 39 — The numerator grows like n^(1/3) and the denominator like n⁴, so the limit is 0.

``check`` takes far terms."""
from fractions import Fraction as F

PARAMS = {'q': F(1, 3)}                         # 3 + n^q above
ANSWER = 0
VARIANTS = [{'q': 4}]


def solve(q=F(1, 3)):
    return 0 if q < 4 else -1


def check(q=F(1, 3)):
    n = 1e30
    return round((1 + 1 / n) * (3 + n ** float(q)) / (5 + n ** (2 / 3) - n ** 4), 6) + 0.0
