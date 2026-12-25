"""ข้อ 29 — the quotient of the sums is cot 22.5°, and cot 22.5° − tan 22.5° = 2 cot 45° = 2.

44 is ``n``. ``check`` adds the terms."""
import math

PARAMS = {'n': 44}
ANSWER = 2
VARIANTS = [{'n': 29}, {'n': 59}, {'n': 10}]


def solve(n):
    return 2 / math.tan(math.radians(n + 1))


def check(n):
    c = math.fsum(math.cos(math.radians(k)) for k in range(1, n + 1))
    s = math.fsum(math.sin(math.radians(k)) for k in range(1, n + 1))
    return c / s - s / c
