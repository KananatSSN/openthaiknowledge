"""ข้อ 14 — 18 members are below 28, so C = 4, A = 19 and B = 8; 38–40 has 11 − 6.

``check`` tries the members in 26–28 … 38–40; w is the 22 members in 32–38."""
from fractions import Fraction

PARAMS = {'w': 22}
ANSWER = 5
VARIANTS = [{'w': 20}]


def solve(w=22):
    c = Fraction(60 * 30, 100) - 14
    A = c + 14 + 12 - 11
    B = 60 - 11 - A - w
    D = 60 - c - 14 - 12 - 16 - 11
    return B - D


def check(w=22):
    for c in range(61):
        if 100 * (c + 14) == 30 * 60:
            D = 60 - (c + 14 + 12 + 16 + 11)
            for u in range(12):                  # u members in 36–38, 11 − u in 38–40
                A = 60 - 11 - w - (11 - u + D)
                if 16 + u == w and 11 + A == c + 14 + 12:
                    return 11 - u
    return None

