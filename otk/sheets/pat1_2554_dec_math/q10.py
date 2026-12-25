"""ข้อ 10 — B = A⁻², and multiplying by A²: A² − 2A + 3I = 0. So b = 2 (the trace) and det A = −3a = 3, a = −1: −2 + 6 = 4.

The equation is p·A⁻¹ − q·B = I. ``check`` tries a and b with the matrices."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3}
ANSWER = 4
VARIANTS = [{'p': 1}, {'q': 6}, {'p': 4, 'q': 9}]


def solve(p, q):
    return Fraction(-2 * q, 3) + 3 * p


def check(p, q):
    R = (0, 1)
    found = set()
    for a in range(-12, 0):
        for b in range(-12, 13):
            d = Fraction(-3 * a)                         # A = [0 3; a b]
            inv = ((b / d, -3 / d), (-a / d, 0 / d))
            B = [[sum(inv[i][k] * inv[k][j] for k in R) for j in R] for i in R]
            if all(p * inv[i][j] - q * B[i][j] == (i == j) for i in R for j in R):
                found.add(2 * a + 3 * b)
    return found.pop() if len(found) == 1 else None
