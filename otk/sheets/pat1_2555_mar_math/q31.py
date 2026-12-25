"""ข้อ 31 — f(x) = (x + 1)x(x − 1)(x − 2)(x − k) + 3x + 2. f(3) − f(−2) = 24(3 − k) − 24(−2 − k) + 15 = 120 + 15 = 135.

The line is y = ``m``x + 2. ``check`` finds the coefficients for several fifth roots."""
from fractions import Fraction

PARAMS = {'m': 3}
ANSWER = 135
VARIANTS = [{'m': 0}, {'m': -4}, {'m': 10}]


def solve(m):
    return 24 * 5 + 5 * m


def check(m):
    out = set()
    for a in range(-3, 4):                                # x⁵ + ax⁴ + bx³ + cx² + dx + e with a chosen freely
        rows = [[Fraction(x) ** k for k in (3, 2, 1, 0)] + [Fraction(m * x + 2 - x ** 5 - a * x ** 4)] for x in (-1, 0, 1, 2)]
        for i in range(4):
            j = next(j for j in range(i, 4) if rows[j][i])
            rows[i], rows[j] = rows[j], rows[i]
            rows[i] = [v / rows[i][i] for v in rows[i]]
            for j in range(4):
                if j != i:
                    rows[j] = [u - rows[j][i] * v for u, v in zip(rows[j], rows[i])]
        b, c, d, e = (r[4] for r in rows)
        f = lambda x: x ** 5 + a * x ** 4 + b * x ** 3 + c * x * x + d * x + e
        out.add(f(3) - f(-2))
    return out.pop() if len(out) == 1 else None
