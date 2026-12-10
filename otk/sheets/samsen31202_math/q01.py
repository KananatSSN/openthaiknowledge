"""ข้อ 1 — from 60 to 300: 49 multiples of 5, 21 of 12 and 5 of 60, so 49 + 21 − 5 = 65.

The answer is the count. ``check`` tests every number."""

PARAMS = {'lo': 60, 'hi': 300, 'a': 5, 'b': 12}
ANSWER = 65
VARIANTS = [{'hi': 500}, {'b': 8}, {'lo': 1, 'hi': 100, 'a': 3, 'b': 7}]


def solve(lo=60, hi=300, a=5, b=12):
    import math
    cnt = lambda d: hi // d - (lo - 1) // d
    return cnt(a) + cnt(b) - cnt(math.lcm(a, b))


def check(lo=60, hi=300, a=5, b=12):
    return sum(1 for n in range(lo, hi + 1) if n % a == 0 or n % b == 0)
