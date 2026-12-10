"""ข้อ 1 — 2/5 + 3/8 = 31/40 of a bottle (option 4).

The answer is the fraction in lowest terms as (numerator, denominator); a mixed number n a/b is (n·b + a, b). ``check`` puts both over the common denominator found by searching multiples."""

from fractions import Fraction

PARAMS = {'x': (0, 2, 5), 'y': (0, 3, 8)}
ANSWER = (31, 40)
VARIANTS = [{'y': (0, 1, 3)}, {'x': (0, 1, 6)}, {'x': (0, 3, 7), 'y': (0, 2, 9)}]


def solve(x=(0, 2, 5), y=(0, 3, 8)):
    a = x[0] + Fraction(x[1], x[2])
    b = y[0] + Fraction(y[1], y[2])
    v = a + b
    v = Fraction(v)
    return (v.numerator, v.denominator)


def check(x=(0, 2, 5), y=(0, 3, 8)):
    d = next(m for m in range(1, x[2] * y[2] + 1) if m % x[2] == 0 and m % y[2] == 0)
    p = (x[0] * x[2] + x[1]) * (d // x[2]) + (y[0] * y[2] + y[1]) * (d // y[2])
    g = next(k for k in range(abs(p) or 1, 0, -1) if p % k == 0 and d % k == 0)
    return (p // g, d // g)
