"""ข้อ 1.3 — ∘((2, 3)) in Z₁₂ × Z₅₁ = lcm(12/gcd(2, 12), 51/gcd(3, 51)) = lcm(6, 17) = 102.

The answer is the order. ``check`` adds the element to itself until it returns to (0, 0).
"""

from math import gcd, lcm

PARAMS = {"g": (2, 3), "m": 12, "n": 51}
ANSWER = 102
VARIANTS = [{"g": (1, 1)}, {"g": (4, 17)}, {"g": (6, 0)}]


def solve(g=(2, 3), m=12, n=51):
    return lcm(m // gcd(g[0], m), n // gcd(g[1], n))


def check(g=(2, 3), m=12, n=51):
    k, a, b = 1, g[0] % m, g[1] % n
    while (a, b) != (0, 0):
        a, b, k = (a + g[0]) % m, (b + g[1]) % n, k + 1
    return k
