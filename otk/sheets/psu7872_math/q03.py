"""ข้อ 3 — lcm(k, 6) = 30 exactly for k = 5, 10, 15, 30; removing them from 1-50 leaves 1275 − 60 = 1215.

The answer is the sum left. ``solve`` keeps the divisors of 30 whose lcm with 6 is 30; ``check`` tests every card."""

PARAMS = {'n': 50, 'm': 6, 'L': 30}
ANSWER = 1215
VARIANTS = [{'n': 100}, {'L': 60}, {'m': 4, 'L': 20}]


def solve(n=50, m=6, L=30):
    from math import gcd
    gone = [d for d in range(1, L + 1) if L % d == 0 and d * m // gcd(d, m) == L and d <= n]
    return n * (n + 1) // 2 - sum(gone)


def check(n=50, m=6, L=30):
    from math import lcm
    return sum(k for k in range(1, n + 1) if lcm(k, m) != L)
