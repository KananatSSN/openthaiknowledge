"""ข้อ 3 — 0.1, 5, 11 and 1/2 are rational; √27/3 = √3 is not.

``check`` tests whether the radicand (with the denominator inside) is a perfect power."""
from fractions import Fraction

PARAMS = {'k': 27}                              # √k/3
ANSWER = 5
VARIANTS = [{'k': 9}]


def solve(k=27):
    return 5 if round(k ** 0.5) ** 2 != k else 0


def check(k=27):
    def rational(q, n):
        def exact(m):
            r = round(m ** (1 / n))
            return any(t ** n == m for t in (r - 1, r, r + 1) if t >= 0)
        return exact(q.numerator) and exact(q.denominator)
    rows = ((Fraction(1, 1000), 3), (Fraction(125), 3), (Fraction(121), 2), (Fraction(2, 8), 2), (Fraction(k, 9), 2))
    return sum(i for i, (q, n) in enumerate(rows, 1) if not rational(q, n))
