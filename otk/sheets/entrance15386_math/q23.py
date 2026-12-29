"""ข้อ 23 — d = 0, c = 2, a + b = −2 and 6a + 2b = 1: a = 5/4, b = −13/4.

``check`` tries quarters."""
from fractions import Fraction as F

PARAMS = {'c': 2, 's': 1}
ANSWER = 1
VARIANTS = [{'c': 1}, {'s': 4}]


def solve(c=2, s=1):
    a = F(s + 2 * c, 4)
    return 8 * a + 4 * (-c - a) + 2 * c


def check(c=2, s=1):
    out, = [8 * a + 4 * b + 2 * c for i in range(-80, 81) for j in range(-80, 81) for a, b in ((F(i, 4), F(j, 4)),)
            if a + b + c == 0 and 2 * b + 6 * a == s]
    return out
