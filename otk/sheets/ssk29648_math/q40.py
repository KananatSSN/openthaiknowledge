"""ข้อ 2.5 — 3/5 < 1.4 gives 2; 2 > −2 gives 4; 4 = 4 gives 16.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'x': (3, 5), 'y': (7, 5), 'z': -2, 'w': 4}
ANSWER = 16
VARIANTS = [{'w': 5}, {'z': 3}, {'x': (9, 5)}]


def solve(x=(3, 5), y=(7, 5), z=-2, w=4):
    def op(a, b):
        return a + b if a < b else (a * b if a == b else a - b)
    v = op(op(op(Fraction(*x), Fraction(*y)), Fraction(z)), Fraction(w))
    return int(v) if v.denominator == 1 else float(v)


def check(x=(3, 5), y=(7, 5), z=-2, w=4):
    def op(a, b):
        if abs(a - b) < 1e-12:
            return a * b
        return a + b if a < b else a - b
    v = op(op(op(x[0] / x[1], y[0] / y[1]), float(z)), float(w))
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
