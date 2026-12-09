"""ข้อ 3 — with t = √(2ˣ) > 0: t² + 5t − 6 = (t + 6)(t − 1) > 0 means t > 1, i.e. x > 0: (0, ∞).

The answer is the lower end of the solution set (lo, ∞). ``k``, ``c`` from k√(2ˣ) > c − 2ˣ. ``check`` scans x."""

PARAMS = {'k': 5, 'c': 6}
ANSWER = 0.0
VARIANTS = [{'k': 1}, {'k': 4, 'c': 12}, {'k': 2, 'c': 15}]
TOL = 1e-7


def solve(k=5, c=6):
    import math
    t = (-k + math.sqrt(k * k + 4 * c)) / 2
    return 2 * math.log2(t)


def check(k=5, c=6):
    import math
    f = lambda x: k * math.sqrt(2 ** x) - (c - 2 ** x)
    lo, hi = -50.0, 50.0
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    return round(hi, 9) + 0.0
