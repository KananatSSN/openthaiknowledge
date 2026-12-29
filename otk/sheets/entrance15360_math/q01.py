"""ข้อ 1 — (2 logₓ 3)(log₉(9 − x)) = logₓ(9 − x), so x(9 − x) = 14 and x = 2, 7; both are allowed as bases.

``check`` puts whole numbers into the equation as printed."""
from math import isqrt, log

PARAMS = {'s': 9, 'p': 14}
ANSWER = 9
VARIANTS = [{'p': 8}, {'s': 11, 'p': 24}]


def solve(s=9, p=14):
    d = isqrt(s * s - 4 * p)
    return sum(x for x in {(s - d) // 2, (s + d) // 2} if x not in (0, 1) and 0 < x < s)


def check(s=9, p=14):
    return sum(x for x in range(2, s)
               if abs(1 + 2 * log(3) / log(x) * log(s - x) / log(9) - log(p) / log(x)) < 1e-9)
