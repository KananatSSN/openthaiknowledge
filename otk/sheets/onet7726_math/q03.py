"""ข้อ 3 — k = 0 gives x(x − 2) = 8 and x = 4; k = −9 gives x = 1 and a negative width. The answer is the pair (width, length).

``check`` tries all whole numbers; s is the 8."""
from math import isqrt

PARAMS = {'s': 8}
ANSWER = (2, 4)
VARIANTS = [{'s': 15}]


def solve(s=8):
    x = 1 + isqrt(s + 1)
    return (x - 2, x)


def check(s=8):
    found = {(x - 2, x) for k in range(-50, 51) if k * k + 9 * k == 0 for x in range(3, 60) if x * (x - 2) == s + k}
    return found.pop() if len(found) == 1 else tuple(sorted(found))

