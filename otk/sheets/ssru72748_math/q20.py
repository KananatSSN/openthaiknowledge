"""ข้อ 14.2 — Ker φ for φ(x) = kx³ mod 21 (k = 7): 7x³ ≡ 0 mod 21 iff 3 | x³ iff 3 | x: Ker φ = 3Z.

The answer is d with Ker φ = dZ. ``solve`` uses d = 21/gcd(k, 21) (21 is square-free); ``check`` takes the gcd of the kernel elements.
"""

from math import gcd

PARAMS = {"k": 7}
ANSWER = 3
VARIANTS = [{"k": 14}, {"k": 0}, {"k": 3}]


def solve(k=7):
    return 21 // gcd(k, 21)


def check(k=7):
    g = 0
    for x in range(-60, 61):
        if k * x ** 3 % 21 == 0:
            g = gcd(g, x)
    return g
