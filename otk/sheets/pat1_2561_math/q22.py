"""ข้อ 22 — with A = log a, B = log b: 3A + 2nB = 1 = 2nA + 3B forces A = B = 1/(3 + 2n), and n(A + B) = 6/7 gives
n = 9. Then n²A − 2nB = 63/21 = 3.

The coefficient 3 is ``k`` (odd, so k ≠ 2n) and 6/7 is ``r``. ``check`` tries n = 1, 2, … and solves for A and B."""
from fractions import Fraction

PARAMS = {'k': 3, 'r': Fraction(6, 7)}
ANSWER = 3
VARIANTS = [{'r': Fraction(4, 5)}, {'r': Fraction(2, 3)}, {'k': 5, 'r': Fraction(2, 3)}]


def solve(k, r):
    n = r * k / (2 * (1 - r))
    if n.denominator != 1:
        return None
    return (n * n - 2 * n) / (k + 2 * n)


def check(k, r):
    found = []
    for n in range(1, 200):
        det = k * k - 4 * n * n
        A = B = Fraction(k - 2 * n, det)
        assert k * A + 2 * n * B == 1 == 2 * n * A + k * B
        if n * (A + B) == r:
            found.append(n * (n * A) - 2 * n * B)
    return found[0] if len(found) == 1 else None
