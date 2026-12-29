"""ข้อ 29 — aˣ and logₐ x undo each other, mirror each other in y = x, and cut the axes at 1.

``check`` tests numbers."""
from math import log, log10

PARAMS = {'a': 10}                              # y = aˣ against log x in statement 2
ANSWER = '4'
VARIANTS = [{'a': 2}]


def solve(a=10):
    return '4' if a == 10 else '1, 3'


def check(a=10):
    X = (-2, -0.5, 0, 1, 1.7)
    one = all(abs(log(b ** x) / log(b) - x) < 1e-9 for b in (0.5, 2, 10) for x in X)
    two = all(abs(log10(a ** x) - x) < 1e-9 for x in X)     # (x, y) on one curve is (y, x) on the other
    three = all(b ** 0 == 1 and log(1) / log(b) == 0 for b in (0.5, 2, 10))
    if one and two and three:
        return '4'
    return ', '.join(str(i) for i, v in enumerate((one, two, three), 1) if v)
