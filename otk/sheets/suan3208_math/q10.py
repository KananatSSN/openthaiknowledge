"""ข้อ 10 — A = 125250 and B = 62750, so 2B − A = 250 and (4/25)(250) = 40.

The answer is the value. ``check`` adds term by term."""

from fractions import Fraction

PARAMS = {'n': 500, 'k': (4, 25)}
ANSWER = 40
VARIANTS = [{'n': 100}, {'k': (2, 5)}, {'n': 1000}]


def solve(n=500, k=(4, 25)):
    A = n * (n + 1) // 2
    B = (n // 2) * (n // 2 + 1)
    v = Fraction(*k) * (2 * B - A)
    return int(v) if v.denominator == 1 else float(v)


def check(n=500, k=(4, 25)):
    A = sum(range(1, n + 1))
    B = sum(range(2, n + 1, 2))
    v = (2 * B - A) * k[0] / k[1]
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
