"""ข้อ 38 — the sums are kn(n + 1) and kn(2n − 1), so aₙ = 2kn and bₙ = k(4n − 3): 2·397/200 = 3.97.

The ratio is (pn + q)/(rn + s) and n is the 100. ``check`` subtracts consecutive sums and confirms both sequences are
arithmetic."""
from fractions import Fraction

PARAMS = {'ratio': (1, 1, 2, -1), 'n': 100}
ANSWER = Fraction(397, 100)
VARIANTS = [{'n': 10}, {'ratio': (3, 2, 1, 4)}, {'ratio': (2, -1, 5, 3), 'n': 25}]


def solve(ratio, n):
    p, q, r, s = ratio
    return Fraction(2 * (r * (2 * n - 1) + s), p * (2 * n - 1) + q)


def check(ratio, n):
    p, q, r, s = ratio
    A, B = [j * (p * j + q) for j in range(n + 1)], [j * (r * j + s) for j in range(n + 1)]
    a, b = ([S[j] - S[j - 1] for j in range(1, n + 1)] for S in (A, B))
    for row in (a, b):
        assert len({y - x for x, y in zip(row, row[1:])}) == 1
    return Fraction(2 * b[-1], a[-1])
