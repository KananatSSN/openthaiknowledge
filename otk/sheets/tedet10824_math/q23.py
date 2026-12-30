"""ข้อ 23 — a + 3(a + 10) = 302.

``check`` slides the shape over the table; s is the sum 302."""
from fractions import Fraction

PARAMS = {'s': 302}
ANSWER = 68
VARIANTS = [{'s': 422}]


def solve(s=302):
    return Fraction(s - 30, 4)


def check(s=302):
    table = [[10 * c + 2 * r + 2 for c in range(60)] for r in range(5)]
    out = [table[r][c - 1] for r in range(1, 4) for c in range(1, 60) if table[r][c - 1] + table[r - 1][c] + table[r][c] + table[r + 1][c] == s]
    return out[0] if len(out) == 1 else None

