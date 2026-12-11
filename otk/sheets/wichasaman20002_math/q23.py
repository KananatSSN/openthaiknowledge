"""ข้อ 23 — after n days she has saved 10(1 + … + n) = 5n(n + 1), which must reach 3700 − 1800 = 1900: n(n + 1) ≥ 380 = 19 · 20, so 19 days.

The answer is the least n. ``check`` saves day by day."""

import math

PARAMS = {'have': 1800, 'price': 3700, 'step': 10}
ANSWER = 19
VARIANTS = [{'have': 1000}, {'price': 2000, 'step': 5}, {'have': 0, 'price': 10}]


def solve(have=1800, price=3700, step=10):
    need = price - have
    n = math.ceil((-1 + math.sqrt(1 + 8 * need / step)) / 2)
    while step * n * (n + 1) // 2 < need:
        n += 1
    while n > 1 and step * (n - 1) * n // 2 >= need:
        n -= 1
    return n


def check(have=1800, price=3700, step=10):
    total, day = have, 0
    while total < price:
        day += 1
        total += step * day
    return day
