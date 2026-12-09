"""ข้อ 23 — x⁹ − y⁹ = (x − y)(x² + xy + y²)(x⁶ + x³y³ + y⁶), and those two factors vanish only at x = y = 0 (not on the line), so
3(x − y) = 2. With x + 3y = 2: y = 1/3, x = 1, x + y = 4/3.

The answer is x + y. ``line`` = (a, b, c) for ax + by = c; ``k`` = (3, 2) for 3(x⁹ − y⁹) = 2(…)(…). ``check`` walks the line and finds
where the original equation changes sign."""

from fractions import Fraction

PARAMS = {'line': (1, 3, 2), 'k': (3, 2)}
ANSWER = 4 / 3
VARIANTS = [{'k': (1, 1)}, {'line': (1, 1, 2)}, {'line': (2, 1, 5)}]
TOL = 1e-6


def solve(line=(1, 3, 2), k=(3, 2)):
    a, b, c = line
    d = Fraction(k[1], k[0])              # x − y
    y = Fraction(c - a * d, a + b)
    x = y + d
    return float(x + y)


def check(line=(1, 3, 2), k=(3, 2)):
    a, b, c = line

    def f(y):
        x = (c - b * y) / a
        return k[0] * (x ** 9 - y ** 9) - k[1] * (x * x + x * y + y * y) * (x ** 6 + x ** 3 * y ** 3 + y ** 6)

    out = []
    ys = [-20.00037 + i * 0.001 for i in range(40001)]
    for lo, hi in zip(ys, ys[1:]):
        if (f(lo) > 0) != (f(hi) > 0):
            for _ in range(80):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if (f(m) > 0) == (f(lo) > 0) else (lo, m)
            out.append(lo + (c - b * lo) / a)
    return out[0] if len(out) == 1 else None
