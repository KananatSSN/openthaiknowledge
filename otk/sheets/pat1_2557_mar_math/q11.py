"""ข้อ 11 — ก: 16 sin³ θ cos² θ = 4 sin θ sin² 2θ = 2 sin θ(1 − cos 4θ) = 2 sin θ + sin 3θ − sin 5θ. ข: sin θ(2 cos θ + 1)(2 cos θ − 1) =
sin θ(4 cos² θ − 1) = sin 3θ. Both are right.

16 is ``k`` and the last 1 of ข is ``e``. ``check`` samples angles."""
import math

PARAMS = {'k': 16, 'e': 1}
ANSWER = 'กข'
VARIANTS = [{'k': 8}, {'e': 2}, {'k': 4, 'e': -1}]


def solve(k, e):
    return ('ก' if k == 16 else '') + ('ข' if e == 1 else '') or 'ไม่มี'


def check(k, e):
    sin, cos = math.sin, math.cos
    ts = [0.37 * j for j in range(1, 30)]
    first = all(abs(k * sin(t) ** 3 * cos(t) ** 2 - 2 * sin(t) - sin(3 * t) + sin(5 * t)) < 1e-9 for t in ts)
    second = all(abs(sin(3 * t) - (sin(2 * t) + sin(t)) * (2 * cos(t) - e)) < 1e-9 for t in ts)
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
