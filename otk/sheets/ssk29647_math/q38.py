"""ข้อ 2.3 — the pool's side profile is a 4 × 1 flat part and a trapezoid 4 long with depths 3 and 1: 12 m², 60 m³ over 5 m; at
40 m³ an hour that is 90 minutes.

The answer is the minutes. The pool is read as the transcript describes it. ``check`` integrates the depth along the length."""

from fractions import Fraction

PARAMS = {'flat': 4, 'slope': 4, 'deep': 3, 'shallow': 1, 'w': 5, 'rate': 40}
ANSWER = 90
VARIANTS = [{'rate': 30}, {'w': 6}, {'deep': 4, 'rate': 50}]


def solve(flat=4, slope=4, deep=3, shallow=1, w=5, rate=40):
    area = flat * shallow + Fraction(slope * (deep + shallow), 2)
    v = area * w * 60 / rate
    return int(v) if v.denominator == 1 else float(v)


def check(flat=4, slope=4, deep=3, shallow=1, w=5, rate=40):
    n = 8000
    L = flat + slope
    depth = lambda x: deep + (shallow - deep) * x / slope if x < slope else shallow
    area = sum(depth((i + 0.5) * L / n) for i in range(n)) * L / n
    v = area * w / rate * 60
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
