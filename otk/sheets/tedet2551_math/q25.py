"""ข้อ 25 — 15 · 30 teeth pass by C.

``check`` turns the wheels tooth by tooth; r is the 15 turns."""
from fractions import Fraction

PARAMS = {'r': 15}
ANSWER = 9
VARIANTS = [{'r': 20}]


def solve(r=15):
    return Fraction(30 * r, 50)


def check(r=15):
    a = b = c = 0                                # teeth passed
    while a < 30 * r:
        a += 1
        b += 1
        c += 1
    assert b == a
    return Fraction(c, 50)

