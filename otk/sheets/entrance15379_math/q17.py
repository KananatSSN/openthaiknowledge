"""ข้อ 17 — a = 4 from r₂ and b = −6 from r₁; x = (y + 2)² − 10 gives [−10, ∞) against [−4, ∞), and r₁ gives two y for one x.

``check`` scans y and tests x."""
from math import sqrt

PARAMS = {'p1': (6, 2), 'p2': (5, 3), 'said': (-10, -4)}
ANSWER = 'ก'
VARIANTS = [{'said': (-10, -5)}, {'p1': (7, 2)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(p1=(6, 2), p2=(5, 3), said=(-10, -4)):
    a = p2[1] ** 2 - p2[0]
    b = p1[0] - p1[1] ** 2 - a * p1[1]
    return _label((b - a * a / 4, -a) == said, False)


def check(p1=(6, 2), p2=(5, 3), said=(-10, -4)):
    a = next(a for a in range(-50, 51) if p2[0] + a >= 0 and sqrt(p2[0] + a) == p2[1])
    b = next(b for b in range(-50, 51) if p1[1] ** 2 + a * p1[1] + b == p1[0])
    xs = [(k / 8) ** 2 + a * k / 8 + b for k in range(-400, 401)]
    return _label((min(xs), -a) == said, len(set(xs)) == len(xs))
