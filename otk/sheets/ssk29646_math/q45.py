"""ข้อ 2.10 — sin²k° + sin²(90 − k)° = 1, so the 44 terms from 2° to 88° add to 22, and 22 − sin 90° = 21.

The answer is the value. ``check`` adds the sines numerically."""

from fractions import Fraction

PARAMS = {'step': 2, 'last': 88}
ANSWER = 21
VARIANTS = [{'step': 1, 'last': 89}, {'step': 3, 'last': 87}, {'step': 6, 'last': 84}]


def solve(step=2, last=88):
    terms = list(range(step, last + 1, step))
    pairs = sum(1 for t in terms if t < 45)
    mid = 45 in terms
    v = Fraction(pairs) + (Fraction(1, 2) if mid else 0) - 1
    return int(v) if v.denominator == 1 else float(v)


def check(step=2, last=88):
    import math
    v = sum(math.sin(math.radians(k)) ** 2 for k in range(step, last + 1, step)) - 1
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
