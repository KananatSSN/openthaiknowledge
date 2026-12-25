"""ข้อ 31 — d divides 895 = 5·179 and 1253 = 7·179, so d = 179 and r = 3456 − 19·179 = 55: 234.

``nums`` are the three numbers. ``check`` tries every d."""
from math import gcd

PARAMS = {'nums': (3456, 2561, 1308)}
ANSWER = 234
VARIANTS = [{'nums': (1059, 1417, 2312)}, {'nums': (17, 28, 50)}, {'nums': (100, 113, 139)}]


def solve(nums):
    a, b, c = nums
    d = gcd(a - b, b - c)
    return d + a % d


def check(nums):
    out = [d + nums[0] % d for d in range(2, max(nums)) if len({n % d for n in nums}) == 1]
    return out[0] if len(out) == 1 else None
