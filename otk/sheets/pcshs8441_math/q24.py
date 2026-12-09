"""ข้อ 24 — 13 pieces from 25 cm rising by 2.5 cm: 13·(25 + 55)/2 = 520 cm.

The answer is the total length. ``check`` adds the pieces."""

from fractions import Fraction

PARAMS = {'n': 13, 'first': 25, 'step': (5, 2)}
ANSWER = 520
VARIANTS = [{'n': 10}, {'first': 30}, {'step': (3, 1)}]


def solve(n=13, first=25, step=(5, 2)):
    last = first + (n - 1) * Fraction(*step)
    v = n * (first + last) / 2
    return int(v) if v.denominator == 1 else float(v)


def check(n=13, first=25, step=(5, 2)):
    v = sum(first + k * Fraction(*step) for k in range(n))
    return int(v) if v.denominator == 1 else float(v)
