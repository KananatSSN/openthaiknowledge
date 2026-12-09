"""ข้อ 11.2 — Ker φ for φ(x) = kx² mod 10 (k = 5): 5x² ≡ 0 iff x is even: Ker φ = 2Z.

The answer is d with Ker φ = dZ. ``check`` takes the gcd of the kernel elements on −40…40.
"""

from math import gcd

PARAMS = {"k": 5}
ANSWER = 2
VARIANTS = [{"k": 0}, {"k": 15}, {"k": 10}]


def solve(k=5):
    """For 5 | k: kx² ≡ 0 mod 10 iff 10 | kx; with k = 5·odd that needs x even, with 10 | k every x."""
    return 1 if k % 10 == 0 else 2


def check(k=5):
    g = 0
    for x in range(-40, 41):
        if k * x * x % 10 == 0:
            g = gcd(g, x)
    return g
