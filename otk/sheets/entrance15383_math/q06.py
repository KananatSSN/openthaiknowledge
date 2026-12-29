"""ข้อ 6 — f′ + 5 is odd, so −10 at −5 becomes 10 at 5.

``check`` picks b, finds a and evaluates."""
from fractions import Fraction as F

PARAMS = {'value': -15}
ANSWER = 5
VARIANTS = [{'value': 0}, {'value': 7}]


def solve(value=-15):
    return -(value + 5) - 5


def check(value=-15):
    out = set()
    for b in (0, 3, -8):
        a = F(value + 5 - 2 * b * -5, 4 * (-5) ** 3)
        out.add(4 * a * 5 ** 3 + 2 * b * 5 - 5)
    answer, = out
    return answer
