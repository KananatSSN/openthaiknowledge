"""ข้อ 19 — 44d = 660, so d = 15 and a₃₆ − a₃₄ = 2d = 30.

``check`` writes the terms."""
from fractions import Fraction

PARAMS = {'first': 60, 'last': 720, 'n': 45, 'i': 36, 'j': 34}
ANSWER = 30
VARIANTS = [{'last': 500}, {'i': 40}, {'n': 23}]


def solve(first=60, last=720, n=45, i=36, j=34):
    return (i - j) * Fraction(last - first, n - 1)


def check(first=60, last=720, n=45, i=36, j=34):
    terms = [Fraction(first * (n - k) + last * (k - 1), n - 1) for k in range(1, max(n, i) + 1)]
    return terms[i - 1] - terms[j - 1]
