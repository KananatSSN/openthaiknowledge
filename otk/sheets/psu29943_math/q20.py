"""ข้อ 20 — k² (k ≤ 2026) is divisible by 18 when 6 | k and not by 5 when 5 ∤ k: 337 − 67 = 270 of 2026, i.e. 135/1013.

The answer is the probability. ``check`` tests every square."""

PARAMS = {'n': 2026, 'd': 18, 'e': 5}
ANSWER = 135 / 1013
VARIANTS = [{'n': 1000}, {'d': 12}, {'e': 7}]
TOL = 1e-12


def solve(n=2026, d=18, e=5):
    import math
    # smallest k with d | k²
    r = 1
    for p in range(2, d + 1):
        if d % p == 0 and all(p % q for q in range(2, p)):
            e_ = 0
            m = d
            while m % p == 0:
                m //= p
                e_ += 1
            r *= p ** ((e_ + 1) // 2)
    good = n // r - n // (r * e // math.gcd(r, e))
    return good / n


def check(n=2026, d=18, e=5):
    return sum(1 for k in range(1, n + 1) if (k * k) % d == 0 and (k * k) % e) / n
