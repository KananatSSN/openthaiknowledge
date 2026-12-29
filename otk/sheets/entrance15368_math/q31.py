"""ข้อ 31 — det(4A⁻ᵏ) = 16/2ᵏ: 8 + 4 + 2 + 1 + ½ + ¼.

``check`` multiplies the matrices."""
from fractions import Fraction as F

PARAMS = {'n': 6, 'k': 4}
ANSWER = 15.75
VARIANTS = [{'n': 4}, {'k': 2}]


def solve(n=6, k=4):
    return k * k * (1 - F(1, 2 ** n))


def check(n=6, k=4):
    inv = ((F(1), F(-1)), (F(-1), F(3, 2)))
    assert [sum(a * b for a, b in zip(r, c)) for r in ((3, 2), (2, 2)) for c in zip(*inv)] == [1, 0, 0, 1]
    M, total = ((1, 0), (0, 1)), 0
    for _ in range(n):
        M = tuple(tuple(sum(a * b for a, b in zip(r, c)) for c in zip(*inv)) for r in M)
        total += (k * M[0][0]) * (k * M[1][1]) - (k * M[0][1]) * (k * M[1][0])
    return total
