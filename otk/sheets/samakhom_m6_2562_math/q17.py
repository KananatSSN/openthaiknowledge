"""ข้อ 17 — with u = log₂ x: ½ log₂ u + log₂ u − 1 = 2, so u = 4 and x = 16.

``s`` is the 2. ``check`` uses bisection on the printed form."""
import math

PARAMS = {'s': 2}
ANSWER = 16
VARIANTS = [{'s': 0.5}, {'s': 3.5}, {'s': -1}]


def solve(s):
    return 2 ** 2 ** ((s + 1) / 1.5)


def check(s):
    lo, hi = 1 + 1e-9, 1e6
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.log(math.log2(x), 4) + math.log2(math.log(x, 4)) < s else (lo, x)
    return lo
