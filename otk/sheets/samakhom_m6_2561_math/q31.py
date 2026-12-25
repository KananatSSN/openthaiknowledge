"""ข้อ 31 — J² = nJ, so in (29I − 3J)(I − 3J) the number before J is −87 − 3 + 9n = 0: n = 10.

``a``, ``b`` and ``c`` are the 29, 3 and 3. ``check`` multiplies matrices of growing size."""
from fractions import Fraction

PARAMS = {'a': 29, 'b': 3, 'c': 3}
ANSWER = 10
VARIANTS = [{'a': 5, 'b': 1, 'c': 1}, {'a': 14, 'b': 2, 'c': 1}, {'a': 11}]


def solve(a, b, c):
    return Fraction(a * c + b, b * c)


def check(a, b, c):
    for n in range(2, 40):
        P = [[a * (i == j) - b for j in range(n)] for i in range(n)]
        Q = [[(i == j) - c for j in range(n)] for i in range(n)]
        if all(sum(P[i][k] * Q[k][j] for k in range(n)) == a * (i == j) for i in range(2) for j in range(n)):
            return n
    return None
