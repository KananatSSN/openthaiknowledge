"""ข้อ 5 — √(9x⁴ + 16x⁴) = 5x². The answer is the option number.

``check`` looks at the growth of each quantity; d is the degree asked for."""
from math import hypot, log2, pi

PARAMS = {'d': 2}
ANSWER = 4
VARIANTS = [{'d': 3}]


def solve(d=2):
    return {4: 1, 3: 2, 2: 4}[d]


def check(d=2):
    f = (lambda x: pi * (2 * x * x) ** 2, lambda x: (3 * x) ** 3, lambda x: 50 + 20 * x, lambda x: hypot(3 * x * x, 4 * x * x), lambda x: (4 * x + 6 * x) / 2 * 2)
    ok = [k for k, g in enumerate(f, 1) if round(log2(g(2.0 ** 41) / g(2.0 ** 40)), 6) == d]
    return ok[0] if len(ok) == 1 else None

