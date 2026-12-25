"""ข้อ 36 — the first determinant is a²b − 5a + 5b, and the second works out to −4 times it: −4·(−17) = 68.

``D`` is the −17. ``check`` picks values of a, finds b and expands the second determinant."""
from fractions import Fraction

PARAMS = {'D': -17}
ANSWER = 68
VARIANTS = [{'D': 5}, {'D': 0}, {'D': 12}]


def solve(D):
    return -4 * D


def check(D):
    def det(M):
        return sum(M[0][i] * (M[1][(i + 1) % 3] * M[2][(i + 2) % 3] - M[1][(i + 2) % 3] * M[2][(i + 1) % 3])
                   for i in range(3))
    seen = set()
    for a in (-3, 0, 1, 2, 7):
        one = lambda b, a=a: det(((1, b, 0), (a, 4, 1), (5, a, -a)))
        b = Fraction(D - one(0)) / (one(1) - one(0))     # the determinant is linear in b
        assert one(b) == D
        seen.add(det(((5 + 2 * a, 2, 5), (8 + a, 2 * b, a), (2 - a, 0, -a))))
    return seen.pop() if len(seen) == 1 else None
