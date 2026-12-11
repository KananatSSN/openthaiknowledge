"""ข้อ 2 — lcm/gcd = 15 splits into coprime pairs (1, 15) and (3, 5); only 35·3 = 105 and 35·5 = 175 lie in
[100, 200], so m + n = 280.

``check`` tries every pair m, n in the range with math.gcd."""
import math

PARAMS = {'g': 35, 'L': 525, 'lo': 100, 'hi': 200}
ANSWER = 280
VARIANTS = [{'g': 20, 'L': 840, 'lo': 100, 'hi': 300}, {'g': 7, 'L': 210, 'lo': 30, 'hi': 80},
            {'g': 11, 'L': 330, 'lo': 50, 'hi': 200}]


def solve(g=35, L=525, lo=100, hi=200):
    if L % g:
        return None
    k = L // g
    sums = set()
    for p in range(1, k + 1):
        if k % p == 0 and math.gcd(p, k // p) == 1:
            m, n = g * p, g * (k // p)
            if lo <= m <= hi and lo <= n <= hi:
                sums.add(m + n)
    return sums.pop() if len(sums) == 1 else None


def check(g=35, L=525, lo=100, hi=200):
    sums = {m + n for m in range(lo, hi + 1) for n in range(lo, hi + 1)
            if math.gcd(m, n) == g and m * n // g == L}
    return sums.pop() if len(sums) == 1 else None
