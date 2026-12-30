"""ข้อ 12 — d = −1, so a₄₅₈₃ = 2563 − 2563 = 0, which is none of A–D.

``check`` walks along the sequence; n is the index asked for."""
from fractions import Fraction

PARAMS = {'n': 4583}
ANSWER = 0
VARIANTS = [{'n': 5000}]


def solve(n=4583):
    return 2020 + 2563 - n


def check(n=4583):
    d = Fraction(2020 - 2563, 2563 - 2020)
    a = 2563
    for _ in range(2020, n):
        a += d
    return int(a)
