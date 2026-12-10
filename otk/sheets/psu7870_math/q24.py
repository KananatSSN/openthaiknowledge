"""ข้อ 24 — P(x) − 12 = a(x − 1)(x − 2)(x − 3) and P(0) = 0 give a = 2, so P(4) = 12 + 2·6 = 24.

The answer is P(ask). ``vals`` are P(1), P(2), P(3). ``solve`` uses Lagrange's formula exactly; ``check`` fits the cubic with numpy."""

from fractions import Fraction

PARAMS = {'vals': (12, 12, 12), 'ask': 4}
ANSWER = 24
VARIANTS = [{'vals': (1, 2, 3)}, {'ask': 5}, {'vals': (1, 4, 9)}]


def solve(vals=(12, 12, 12), ask=4):
    xs, ys = (0, 1, 2, 3), (0,) + tuple(vals)
    total = Fraction(0)
    for i in range(4):
        term = Fraction(ys[i])
        for j in range(4):
            if j != i:
                term *= Fraction(ask - xs[j], xs[i] - xs[j])
        total += term
    return int(total) if total.denominator == 1 else float(total)


def check(vals=(12, 12, 12), ask=4):
    import numpy as np
    c = np.polyfit([0, 1, 2, 3], [0] + list(vals), 3)
    v = float(np.polyval(c, ask))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
