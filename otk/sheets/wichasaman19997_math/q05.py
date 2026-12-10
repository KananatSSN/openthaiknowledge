"""ข้อ 5 — det(2A) = 2³ det A = 24, so det A = 3 and det(A⁻¹) = 1/3.

The answer is det(A⁻¹). ``check`` builds a matrix with that determinant, inverts it by Gauss–Jordan,
and expands the inverse's determinant."""

from fractions import Fraction
from itertools import permutations

PARAMS = {'k': 2, 'value': 24, 'n': 3}
ANSWER = Fraction(1, 3)
VARIANTS = [{'value': -40}, {'k': 3, 'value': 54}, {'n': 2, 'value': 12}]


def solve(k=2, value=24, n=3):
    return Fraction(k) ** n / value


def _det(m):
    n, total = len(m), Fraction(0)
    for p in permutations(range(n)):
        sign = (-1) ** sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n))
        prod = Fraction(sign)
        for i in range(n):
            prod *= m[i][p[i]]
        total += prod
    return total


def check(k=2, value=24, n=3):
    d = Fraction(value) / Fraction(k) ** n
    a = [[Fraction(1 if i == j else (1 if j == i + 1 else 0)) for j in range(n)] for i in range(n)]
    a[0][0] = d                                        # upper triangular: det = d
    aug = [row + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(a)]
    for i in range(n):
        piv = aug[i][i]
        aug[i] = [x / piv for x in aug[i]]
        for r in range(n):
            if r != i:
                f = aug[r][i]
                aug[r] = [x - f * y for x, y in zip(aug[r], aug[i])]
    return _det([row[n:] for row in aug])
