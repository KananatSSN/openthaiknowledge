"""ข้อ 21 — (1) (x² − 1)((1 + i)x + 1 + 2i) = 0 has the real roots ±1; (2) |z|⁶ = 1/8.

``check`` looks for real roots in hundredths and builds a sixth root."""
from math import cos, pi, sin

PARAMS = {'end': 1.5, 'm': 8}                   # z⁶ = i/m
ANSWER = '(1), (2)'
VARIANTS = [{'end': 0.5}, {'m': 27}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(end=1.5, m=8):
    return _label(end >= 1, m == 8)


def check(end=1.5, m=8):
    roots = [k / 100 for k in range(-1000, 1001)
             if abs((1 + 1j) * (k / 100) ** 3 + (1 + 2j) * (k / 100) ** 2 - (1 + 1j) * k / 100 - (1 + 2j)) < 1e-9]
    lo, hi = 0.0, 2.0
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if r ** 6 < 1 / m else (lo, r)
    z = lo * complex(cos(pi / 12), sin(pi / 12))
    assert abs(z ** 6 - 1j / m) < 1e-9
    return _label(all(-end <= x <= end for x in roots), abs(abs(z.conjugate()) ** 2 - 0.5) < 1e-9)
