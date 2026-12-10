"""ข้อ 2 — with (a, b) = 50, a = 50m and b = 50n, (m, n) = 1 and mn = 12; only 150 and 200 are both three-digit, so a + b = 350.

The answer is a + b, or None when the digit condition leaves no single pair. ``check`` tries every
pair of multiples of the ห.ร.ม."""

import math

PARAMS = {'g': 50, 'lcm': 600, 'digits': 3}
ANSWER = 350
VARIANTS = [{'g': 92, 'lcm': 920}, {'g': 12, 'lcm': 180, 'digits': 2}, {'g': 40, 'lcm': 840}]


def solve(g=50, lcm=600, digits=3):
    k, lo, hi = lcm // g, 10 ** (digits - 1), 10 ** digits
    sums = {g * (m + k // m) for m in range(1, math.isqrt(k) + 1)
            if k % m == 0 and math.gcd(m, k // m) == 1
            and lo <= g * m < hi and lo <= g * (k // m) < hi}
    return sums.pop() if len(sums) == 1 else None


def check(g=50, lcm=600, digits=3):
    lo, hi = 10 ** (digits - 1), 10 ** digits
    sums = {a + b for a in range(g, hi, g) for b in range(a, hi, g)
            if a >= lo and math.gcd(a, b) == g and a * b // g == lcm}
    return sums.pop() if len(sums) == 1 else None
