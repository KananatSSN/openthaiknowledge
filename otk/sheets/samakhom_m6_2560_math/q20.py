"""ข้อ 20 — 2017 = 9² + 44², the only way (2017 is prime): y = 44.

``n`` is the 2017. ``solve`` goes down from the largest y; ``check`` tries all pairs."""
import math

PARAMS = {'n': 2017}
ANSWER = 44
VARIANTS = [{'n': 13}, {'n': 101}, {'n': 1997}]


def solve(n):
    y = math.isqrt(n)
    while math.isqrt(n - y * y) ** 2 != n - y * y:
        y -= 1
    return y


def check(n):
    out = [y for y in range(1, 100) for x in range(1, y) if x * x + y * y == n]
    return out[0] if len(out) == 1 else None
