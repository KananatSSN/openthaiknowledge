"""ข้อ 20 — this is the variance of a binomial variable, 2562x(1 − x), greatest at x = ½: 640.5.

``n`` is the 2562. ``check`` adds the terms exactly for a few x."""
from fractions import Fraction

PARAMS = {'n': 2562}
ANSWER = Fraction(1281, 2)
VARIANTS = [{'n': 1}, {'n': 10}, {'n': 77}]


def solve(n):
    return Fraction(n, 4)


def check(n):
    values = []
    for p, q in ((2, 5), (9, 20), (1, 2), (11, 20)):
        term, total = (q - p) ** n, 0                     # C(n, k)·pᵏ·(q − p)ⁿ⁻ᵏ
        for k in range(n + 1):
            total += (k * q - n * p) ** 2 * term
            term = term * (n - k) * p // ((k + 1) * (q - p))
        values.append(Fraction(total, q ** (n + 2)))
    assert max(values) == values[2]
    return max(values)
