"""ข้อ 20 — ก cos x − sin x changes sign at 5π/4, inside the interval; ข tan x = sin x/cos x ≥ sin x where 0 < cos x < 1.

``check`` tests many points of both intervals."""
from math import cos, pi, sin, tan

PARAMS = {'first': (1, 1.5), 'second': (0, 0.5)}
ANSWER = 'ข'
VARIANTS = [{'first': (1.25, 1.5)}, {'second': (0.5, 1)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(first=(1, 1.5), second=(0, 0.5)):
    return _label(1.25 <= first[0] and first[1] <= 2.25, second == (0, 0.5))


def check(first=(1, 1.5), second=(0, 0.5)):
    def inside(ends, n=997):
        return [pi * (ends[0] + (ends[1] - ends[0]) * i / n) for i in range(1, n)]
    return _label(all(cos(x) >= sin(x) - 1e-12 for x in inside(first)), all(tan(x) >= sin(x) for x in inside(second)))
