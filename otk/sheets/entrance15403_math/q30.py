"""ข้อ 30 — 1 + 1/(2ᵏ + 1) = 2(2ᵏ⁻¹ + 1)/(2ᵏ + 1), so the product is 2⁷ · 2/(2⁷ + 1) = 256/129.

``check`` multiplies the factors as fractions."""
from fractions import Fraction as F

PARAMS = {'d': 129}
ANSWER = '4'
VARIANTS = [{'d': 127}]


def solve(d=129):
    # telescoping: 2 − 1/(2ᵏ + 1) = (2ᵏ⁺¹ + 1)/(2ᵏ + 1), 2 + 1/(2ᵏ − 1) = (2ᵏ⁺¹ − 1)/(2ᵏ − 1); 3 is 2ᵏ/(2ᵏ − 1), more than 2 · 4/3
    first, second, fourth = F(2 ** 8 + 1, 3), F(2 ** 8 - 1), F(2 ** 8, 2 ** 7 + 1)
    v = F(2 ** 8, d)
    return '1' if v == first else '2' if v == second else '4' if v == fourth else '3' if v > F(8, 3) else '5'


def check(d=129):
    p = [F(1)] * 4
    for k in range(1, 8):
        a, b = F(1, 2 ** k + 1), F(1, 2 ** k - 1)
        p = [v * w for v, w in zip(p, (2 - a, 2 + b, 1 + b, 1 + a))]
    return ', '.join(str(i) for i, v in enumerate(p, 1) if v == F(256, d)) or '5'
