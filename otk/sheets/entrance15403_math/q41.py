"""ข้อ 41 — 3 · ⅔ − 4 · 3/2 = −4 and 9 · ⅔ + 2 · 3/2 = 9. A in 1 turns by a third of a circle, so A³ = I; in 2, B = A⁻¹; in 4 one row is doubled, so the two sides are equal.

``check`` multiplies the matrices."""
from fractions import Fraction as F
from math import sqrt

PARAMS = {'n': 2}                               # Aⁿ = I in statement 1
ANSWER = '3'
VARIANTS = [{'n': 3}]


def solve(n=2):
    return '1, 3' if n % 3 == 0 else '3'


def check(n=2):
    def mul(p, q):
        return [[sum(x * y for x, y in zip(r, c)) for c in zip(*q)] for r in p]

    def det(m):
        (a, b, c), (d, e, f), (g, h, i) = m
        return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
    A = [[-1 / 2, sqrt(3) / 2], [-sqrt(3) / 2, -1 / 2]]
    P = [[1, 0], [0, 1]]
    for _ in range(n):
        P = mul(P, A)
    one = abs(P[0][0] - 1) + abs(P[0][1]) + abs(P[1][0]) + abs(P[1][1] - 1) < 1e-9
    U, V = [[1, 3], [2, 5]], [[-5, 3], [2, -1]]
    three = mul([[3, -4], [9, 2]], [[F(2, 3)], [F(3, 2)]]) == [[-4], [9]]
    four = 2 * det([[1, 2, 3], [2, 1, 1], [3, 2, 2]]) != det([[1, 2, 3], [4, 2, 2], [3, 2, 2]])
    return ', '.join(str(i) for i, v in enumerate((one, mul(U, V) != mul(V, U), three, four), 1) if v) or '5'
