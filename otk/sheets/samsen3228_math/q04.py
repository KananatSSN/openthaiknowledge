"""ข้อ 4 — age 10t + u with t + u = 9 and 10t + u + 8 = (10u + t) − 1 gives u = t + 1: age 45, and 2·4 − 5 = 3.

The answer is 2t − u. ``check`` tries every two-digit age."""

from fractions import Fraction

PARAMS = {'s': 9, 'later': 8, 'gap': 1}
ANSWER = 3
VARIANTS = [{'s': 11}, {'later': 17}, {'s': 7, 'later': 26}]


def solve(s=9, later=8, gap=1):
    # 9u − 9t = later + gap
    d = Fraction(later + gap, 9)
    t = (s - d) / 2
    u = t + d
    v = 2 * t - u
    return int(v) if v.denominator == 1 else None


def check(s=9, later=8, gap=1):
    for age in range(10, 100):
        t, u = divmod(age, 10)
        if t + u == s and age + later == 10 * u + t - gap:
            return 2 * t - u
    return None
