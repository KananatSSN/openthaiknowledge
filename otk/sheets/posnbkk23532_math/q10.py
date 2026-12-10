"""ข้อ 10 — roots r < s with r + s = a ≤ 9 and rs = b < a force r = 1, so s = 2, …, 8: 7 pairs.

The answer is the count over digits 0 to D − 1. ``check`` tries every (a, b)."""

PARAMS = {'D': 10}
ANSWER = 7
VARIANTS = [{'D': 8}, {'D': 12}, {'D': 20}]
NOTE = 'With r = 1 the pair is (s + 1, s) for 2 ≤ s ≤ D − 2.'


def solve(D=10):
    return max(0, D - 1 - 2)


def check(D=10):
    import math
    cnt = 0
    for a in range(D):
        for b in range(a):
            d = a * a - 4 * b
            if d > 0 and math.isqrt(d) ** 2 == d and (a - math.isqrt(d)) % 2 == 0 and (a - math.isqrt(d)) // 2 > 0:
                cnt += 1
    return cnt
