"""ข้อ 26 — Cᵗ = A⁻¹B = [[−1, 0], [2, 1]], so det C = −1 and a² + c² = 1.

``check`` tries whole entries for C."""
from itertools import product

PARAMS = {'B': ((3, 2), (1, 0))}
ANSWER = '-1, 1'
VARIANTS = [{'B': ((3, 5), (1, -1))}, {'B': ((4, 1), (0, -1))}]


def solve(B=((3, 2), (1, 0))):
    # A⁻¹ = ½[[0, −2], [1, 1]]
    a, c = -B[1][0], -B[1][1]
    b, d = (B[0][0] + B[1][0]) / 2, (B[0][1] + B[1][1]) / 2
    return f'{a * d - b * c:g}, {a * a + c * c:g}'


def check(B=((3, 2), (1, 0))):
    for a, b, c, d in product(range(-6, 7), repeat=4):
        if (a + 2 * b, c + 2 * d) == B[0] and (-a, -c) == B[1]:
            return f'{a * d - b * c}, {a * a + c * c}'
