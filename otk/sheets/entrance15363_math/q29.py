"""ข้อ 29 — f = x³/3 − 3x²/2 + 2x + c, and the integral 4/3 + 2c = 4 gives c = f(0).

``check`` tries c in twelfths with exact Simpson sums."""
from fractions import Fraction as F

PARAMS = {'total': 4}
ANSWER = F(4, 3)
VARIANTS = [{'total': 2}, {'total': 0}]


def solve(total=4):
    return F(total, 2) - F(2, 3)


def check(total=4):
    def rise(b):
        return b / 6 * sum(w * (x * x - 3 * x + 2) for w, x in ((1, F(0)), (4, b / 2), (1, b)))
    for i in range(-240, 241):
        c = F(i, 12)
        if F(2, 6) * (c + 4 * (c + rise(F(1))) + c + rise(F(2))) == total:
            return c
