"""ข้อ 6 — a row swap negates the determinant and scaling a 3 × 3 matrix by 1/5 multiplies it by 1/125: −10/125 = −2/25.

The answer is det((1/k)B). ``check`` expands the determinant of an actual matrix by permutations."""

from fractions import Fraction
from itertools import permutations

PARAMS = {'d': 10, 'k': 5, 'n': 3}
ANSWER = Fraction(-2, 25)
VARIANTS = [{'d': -4}, {'k': 2}, {'n': 2, 'k': 3}, {'n': 4, 'd': 7}]


def solve(d=10, k=5, n=3):
    return -Fraction(d) / Fraction(k) ** n


def _det(m):
    n, total = len(m), Fraction(0)
    for p in permutations(range(n)):
        sign = (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        prod = Fraction(sign)
        for i in range(n):
            prod *= m[i][p[i]]
        total += prod
    return total


def check(d=10, k=5, n=3):
    a = [[Fraction(i + j + (d if i == j == 0 else 0) + (1 if i == j else 0)) for j in range(n)]
         for i in range(n)]
    a[0] = [x * d / _det(a) for x in a[0]]                 # rescale a row so det(A) = d
    b = [a[1], a[0]] + a[2:]
    return _det([[x / k for x in row] for row in b])
