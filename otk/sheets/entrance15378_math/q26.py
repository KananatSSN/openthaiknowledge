"""ข้อ 26 — B = (A⁻¹)², so 1/4 being an eigenvalue of B makes 2 or −2 one of A: 4 ∓ 2a + 2 = 0, and a > 0 gives 3.

``check`` builds B for whole a and tests the determinant."""
from fractions import Fraction as F

PARAMS = {'d': 2, 'k': 2}
ANSWER = 3
VARIANTS = [{'d': 6}, {'k': 1, 'd': 3}]


def solve(d=2, k=2):
    # A = [[0, −d], [1, a]]: k² − ak + d = 0
    return F(k * k + d, k)


def check(d=2, k=2):
    for a in range(1, 100):
        inv = [F(a, d), F(1), F(-1, d), F(0)]
        B = [inv[0] ** 2 + inv[1] * inv[2], inv[0] * inv[1] + inv[1] * inv[3],
             inv[2] * inv[0] + inv[3] * inv[2], inv[2] * inv[1] + inv[3] ** 2]
        if (k * k * B[0] - 1) * (k * k * B[3] - 1) - k ** 4 * B[1] * B[2] == 0:
            return a
