"""ข้อ 20 — ωᵏ = cis 60k° is real exactly when 3 | k: 854 times, so the sum is 2563 − 854 = 1709, none of A–D.

The key prints 854, the number of real powers. ``check`` follows the powers exactly in the form a + bω; n is the last
exponent."""
PARAMS = {'n': 2563}
ANSWER = 1709
VARIANTS = [{'n': 1000}]


def solve(n=2563):
    return n - n // 3


def check(n=2563):
    a, b, total = 1, 0, 0
    for _ in range(n):
        a, b = -b, a + b                    # ω² = ω − 1
        total += b != 0
    return total
