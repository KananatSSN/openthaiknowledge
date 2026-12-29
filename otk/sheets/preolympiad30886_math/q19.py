"""ข้อ 19 — lcm(a, 306) = 2a holds for every odd multiple of 153, so the question is not determined.

The least such a is 153 = 3²·17, giving the intended 17 (83 and 97 also occur, for a = 153·83 and
153·97). 306 is ``n``; the answer uses the least a. ``check`` searches for it."""
import math

PARAMS = {'n': 306}
ANSWER = 17
VARIANTS = [{'n': 70}, {'n': 66}, {'n': 390}]


def largest_prime(n):
    return max(p for p in range(2, n + 1) if n % p == 0 and all(p % d for d in range(2, p)))


def solve(n=306):
    return largest_prime(n // 2)                 # n = 2m with m odd, and the least a is m


def check(n=306):
    a = next(a for a in range(1, 10 * n) if math.lcm(a, n) == 2 * a)
    p = 1
    while a > 1:
        p += 1
        while a % p == 0:
            a //= p
    return p
