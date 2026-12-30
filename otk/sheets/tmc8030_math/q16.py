"""ข้อ 16 — Triangles BCD and BAC are similar, so BC² = 20 · 45 = 900 and BC = 30.

``check`` compares the angles with coordinates; da is DA."""
from math import atan2, cos, sin

PARAMS = {'da': 25}
ANSWER = 30
VARIANTS = [{'da': 60}]


def solve(da=25):
    return (20 * (20 + da)) ** 0.5


def check(da=25):
    values = set()
    for t in (0.5, 0.8, 1.1):                               # the angle at B
        lo, hi = 20.0, 20.0 + da
        for _ in range(200):
            a = (lo + hi) / 2
            x, y = a * cos(t), a * sin(t)                   # B = (0, 0), D = (20, 0), A = (20 + da, 0), C = (x, y)
            dcb = atan2(y, x) - atan2(y, x - 20)
            dac = atan2(y, 20 + da - x)
            lo, hi = (a, hi) if -dcb > dac else (lo, a)
        values.add(round(lo, 6))
    assert len(values) == 1
    return values.pop()
