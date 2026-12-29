"""ข้อ 1 — a = (√b)⁶ = b³.

The answer is the power of b. ``check`` uses numbers."""
import math

PARAMS = {'root': 6}
ANSWER = 3
VARIANTS = [{'root': 4}, {'root': 10}, {'root': 7}]


def solve(root=6):
    return root / 2


def check(root=6):
    b = 1.7
    a = math.prod([math.sqrt(b)] * root)
    return math.log(a) / math.log(b)
