"""ข้อ 12 — 1/x = 1/a + 1/b, 1/y = 1/c − 1/b and 1/z = 1/a − 1/c add to 2/a, so a = 2xyz/(xy + xz + yz) (option 3).

The answer is the formula that gives a. ``solve`` tests the four formulas on the given a, b, c; ``check`` on another triple scaled
from it."""

from fractions import Fraction

PARAMS = {'a': 2, 'b': 7, 'c': 3}
ANSWER = 3
VARIANTS = [{'a': 1, 'b': 5, 'c': 2}, {'a': 3, 'b': 11, 'c': 4}, {'a': 5, 'b': 9, 'c': 7}]
NOTE = 'Each variant is a triple with 0 < a < c < b, so x, y and z are defined.'


def solve(a=2, b=7, c=3):
    a, b, c = Fraction(a), Fraction(b), Fraction(c)
    x, y, z = a * b / (a + b), b * c / (b - c), c * a / (c - a)
    forms = [lambda: 2 * x * y * z / (x * y - y * z + x * z), lambda: 2 * x * y * z / (x * z - x * y + y * z),
             lambda: 2 * x * y * z / (x * y + x * z + y * z), lambda: 2 * x * y * z / (x * y - y * z - x * z)]
    sts = []
    for f in forms:
        try:
            sts.append(f() == a)
        except ZeroDivisionError:
            sts.append(False)
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(a=2, b=7, c=3):
    sts = [True] * 4
    for k in (1.0, 1.7, 2.9):
        A, B, C = a * k, b * k + 1, c * k + 0.5
        x, y, z = A * B / (A + B), B * C / (B - C), C * A / (C - A)
        forms = [(x * y - y * z + x * z), (x * z - x * y + y * z), (x * y + x * z + y * z), (x * y - y * z - x * z)]
        for i, d in enumerate(forms):
            sts[i] = sts[i] and abs(d) > 1e-12 and abs(2 * x * y * z / d - A) < 1e-9
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
