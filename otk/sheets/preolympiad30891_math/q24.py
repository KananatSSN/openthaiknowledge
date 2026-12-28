"""ข้อ 24 — √169 + √196 = 13 + 14 = 27.

``check`` searches for the whole-number roots."""
import math

PARAMS = {'a': 169, 'b': 196}
ANSWER = 27
VARIANTS = [{'a': 225}, {'b': 400}, {'a': 121, 'b': 289}]


def solve(a=169, b=196):
    return math.sqrt(a) + math.sqrt(b)


def check(a=169, b=196):
    return sum(next(k for k in range(n + 1) if k * k == n) for n in (a, b))
