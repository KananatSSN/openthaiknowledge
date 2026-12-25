"""ข้อ 27 — Sₙ = ¼ − 1/(2(n + 1)(n + 2)), so (k + 1)(k + 2) > 5000: 71·72 = 5112 and k = 70.

``gap`` is the 0.0001. ``check`` adds the terms."""
from fractions import Fraction

PARAMS = {'gap': Fraction(1, 10000)}
ANSWER = 70
VARIANTS = [{'gap': Fraction(1, 100)}, {'gap': Fraction(1, 1000)}, {'gap': Fraction(1, 7)}]


def solve(gap):
    k = 1
    while 2 * (k + 1) * (k + 2) * gap <= 1:
        k += 1
    return k


def check(gap):
    s, k = 0, 0
    while True:
        k += 1
        s += Fraction(1, k * (k + 1) * (k + 2))
        if abs(s - Fraction(1, 4)) < gap:
            return k
