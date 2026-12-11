"""ข้อ 20 — any arrangement not led by 0 is over 700000: 6!/(2!2!) = 180 arrangements, 5!/(2!2!) = 30 led by 0, so 150.

Digits and a threshold T with as many digits. ``solve`` counts digit by digit against T; ``check`` lists every
distinct arrangement."""
import itertools
import math
from collections import Counter

PARAMS = {'digits': (0, 7, 7, 8, 8, 9), 'T': 700000}
ANSWER = 150
VARIANTS = [{'T': 800000}, {'T': 870000}, {'digits': (0, 1, 1, 2, 3), 'T': 20000}]


def arrangements(cnt):
    n = sum(cnt.values())
    out = math.factorial(n)
    for v in cnt.values():
        out //= math.factorial(v)
    return out


def solve(digits=(0, 7, 7, 8, 8, 9), T=700000):
    t = [int(ch) for ch in str(T)]
    if len(t) != len(digits):
        return None
    cnt = Counter(digits)
    total = 0
    for i, ti in enumerate(t):
        for d in sorted(cnt):
            if cnt[d] == 0 or d <= ti or (i == 0 and d == 0):
                continue
            cnt[d] -= 1
            total += arrangements(cnt)
            cnt[d] += 1
        if cnt[ti] == 0:
            return total
        cnt[ti] -= 1
    return total                     # equal to T itself is not counted


def check(digits=(0, 7, 7, 8, 8, 9), T=700000):
    nums = {int(''.join(map(str, p))) for p in itertools.permutations(digits) if p[0] != 0}
    return sum(1 for x in nums if x > T)
