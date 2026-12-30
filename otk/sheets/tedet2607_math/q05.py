"""ข้อ 5 — (2x − 5y)(3x + 4y) has the sum 5x − y.

``check`` searches the factors with positive x coefficients; m is the −7."""
from math import gcd

PARAMS = {'m': -7}
ANSWER = 4
VARIANTS = [{'m': 19}]


def solve(m=-7):
    # the pair of numbers with the product -120 and the sum m
    u, v = next((s, m - s) for s in range(-120, 0) if s * (m - s) == -120)
    k = gcd(6, u)
    # 6xx + uxy = kx(6x/k + uy/k), and the rest is (vk/6)y times the same bracket
    return k + 6 // k + v * k // 6 + u // k


def check(m=-7):
    out = {p + r + s + t for p in range(1, 7) for r in range(1, 7) if p * r == 6 for s in range(-20, 21) for t in range(-20, 21)
           if s * t == -20 and p * t + r * s == m}
    return out.pop() if len(out) == 1 else None

