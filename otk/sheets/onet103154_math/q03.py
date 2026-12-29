"""ข้อ 3 — √5 − √3 = 0.50402 is above 2.237 − 1.733 = 0.504, so only the statement on the sum holds.

A difference is bounded by crossing the ends, not by pairing them. ``lo``, ``hi`` are the ends in thousandths.
The answer lists the true statements. ``check`` compares integer square roots with 12 decimals."""
import math

PARAMS = {'x': 5, 'y': 3, 'x_ends': (2235, 2237), 'y_ends': (1731, 1733)}
ANSWER = 'ก'
VARIANTS = [{'x': 7, 'x_ends': (2645, 2646)}, {'x_ends': (2235, 2238), 'y_ends': (1731, 1733)}]


def solve(x=5, y=3, x_ends=(2235, 2237), y_ends=(1731, 1733)):
    a, b = 1000 * math.sqrt(x), 1000 * math.sqrt(y)
    true = [x_ends[0] + y_ends[0] <= a + b <= x_ends[1] + y_ends[1],
            x_ends[0] - y_ends[0] <= a - b <= x_ends[1] - y_ends[1]]
    return ', '.join(n for n, t in zip('กข', true) if t) or 'ไม่มี'


def check(x=5, y=3, x_ends=(2235, 2237), y_ends=(1731, 1733)):
    k = 10 ** 12
    a, b = math.isqrt(x * k * k), math.isqrt(y * k * k)
    unit = k // 1000
    true = []
    if (x_ends[0] + y_ends[0]) * unit <= a + b <= (x_ends[1] + y_ends[1]) * unit:
        true.append('ก')
    if (x_ends[0] - y_ends[0]) * unit <= a - b <= (x_ends[1] - y_ends[1]) * unit:
        true.append('ข')
    return ', '.join(true) or 'ไม่มี'
