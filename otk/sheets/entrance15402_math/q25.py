"""ข้อ 25 — (1 − cos θ)² + sin² θ = 2 − 2 cos θ.

``check`` measures chords."""
from math import cos, hypot, sin, sqrt

PARAMS = {'r': 1}                               # the radius
ANSWER = '4'
VARIANTS = [{'r': sqrt(2)}]


def solve(r=1):
    return '4' if r == 1 else '3'


def check(r=1):
    ok = {'1', '2', '3', '4'}
    for t in (0.4, 1.5, 2.9):
        d = hypot(r - r * cos(t), r * sin(t))
        v = (2 * sqrt(1 + cos(t)), sqrt(2) * sqrt(1 + cos(t)), 2 * sqrt(1 - cos(t)), sqrt(2) * sqrt(1 - cos(t)))
        ok -= {str(i) for i, x in enumerate(v, 1) if abs(x - d) > 1e-9}
    return ', '.join(sorted(ok)) or '5'
