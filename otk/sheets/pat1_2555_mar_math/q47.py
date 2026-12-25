"""ข้อ 47 — d divides 1417 − 1059 = 358 = 2·179 and 2312 − 1417 = 895 = 5·179, so d = 179, r = 164 and d + r = 343.

``nums`` are the three numbers; the differences must share only one divisor over 1. ``check`` tries every d."""
from math import gcd

PARAMS = {'nums': (1059, 1417, 2312)}
ANSWER = 343
VARIANTS = [{'nums': (20, 33, 59)}, {'nums': (100, 131, 224)}, {'nums': (5, 12, 40)}]


def solve(nums):
    a, b, c = nums
    d = gcd(b - a, c - b)
    return d + a % d


def check(nums):
    found = [d + nums[0] % d for d in range(2, max(nums)) if len({v % d for v in nums}) == 1]
    return found[0] if len(found) == 1 else None
