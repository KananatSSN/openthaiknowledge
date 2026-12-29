"""ข้อ 24 — (1/4)(det A)² = 16 gives det A = 8 and x = 2; then 8A⁻¹ + 2Aᵗ = [[9, 1], [1, 9]].

``check`` tries whole x and adds the matrices."""
from fractions import Fraction as F

PARAMS = {'value': 16}
ANSWER = 80
VARIANTS = [{'value': F(9, 4)}, {'value': F(225, 4)}]


def solve(value=16):
    d = 2 * float(value) ** 0.5
    s = (1 + d) ** 0.5                  # 1 + x; A has eigenvalues s ± 1, and s² − 1 = d
    return (8 / (s + 1) + 2 * (s + 1)) * (8 / (s - 1) + 2 * (s - 1))


def check(value=16):
    for x in range(1, 50):
        s = 1 + x
        half = [[F(s * s + 1, 2), F(2 * s, 2)], [F(2 * s, 2), F(s * s + 1, 2)]]
        if half[0][0] ** 2 - half[0][1] ** 2 == value:
            d = s * s - 1
            p, q = F(8 * s, d) + 2 * s, F(-8, d) + 2
            return p * p - q * q
