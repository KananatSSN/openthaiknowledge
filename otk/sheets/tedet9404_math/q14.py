"""ข้อ 14 — 4 5/6.

``check`` works in twelfths; d is the dry part in twelfths."""
from fractions import Fraction

PARAMS = {'d': 9}
ANSWER = 15
VARIANTS = [{'d': 10}]


def solve(d=9):
    x = Fraction(5 * 12 + 7 - d, 12)
    whole = x.numerator // x.denominator
    rest = x - whole
    return whole + rest.numerator + rest.denominator


def check(d=9):
    whole, top = divmod(67 - d, 12)
    k = max(k for k in range(1, 13) if top % k == 0 and 12 % k == 0)
    return whole + top // k + 12 // k

