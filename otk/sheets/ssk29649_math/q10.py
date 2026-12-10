"""ข้อ 1.10 — ค.ร.น.(21, 39) = 273 and ห.ร.ม. = 3: 276.

The answer is 21 ⊗ 39. ``check`` searches both."""

PARAMS = {'a': 21, 'b': 39}
ANSWER = 276
VARIANTS = [{'b': 35}, {'a': 24}, {'a': 18, 'b': 30}]


def solve(a=21, b=39):
    import math
    return math.lcm(a, b) + math.gcd(a, b)


def check(a=21, b=39):
    g = max(d for d in range(1, min(a, b) + 1) if a % d == 0 and b % d == 0)
    m = next(k for k in range(max(a, b), a * b + 1) if k % a == 0 and k % b == 0)
    return m + g
