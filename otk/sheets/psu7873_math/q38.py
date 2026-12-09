"""ข้อ 38 — 3ᵏ starts with 9 when the fractional part of k·log₁₀3 is at least log₁₀9; for k = 1 to 2568 that happens 118 times.

The answer is the count. ``solve`` uses logarithms; ``check`` writes out every power."""

PARAMS = {'b': 3, 'n': 2568, 'lead': 9}
ANSWER = 118
VARIANTS = [{'n': 1000}, {'lead': 1}, {'b': 2, 'n': 500}]


def solve(b=3, n=2568, lead=9):
    import math
    lg = math.log10(b)
    lo, hi = math.log10(lead), math.log10(lead + 1)
    return sum(1 for k in range(1, n + 1) if lo <= (k * lg) % 1 < hi)


def check(b=3, n=2568, lead=9):
    p, count = 1, 0
    for _ in range(n):
        p *= b
        count += str(p)[0] == str(lead)
    return count
