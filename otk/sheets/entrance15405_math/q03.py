"""ข้อ 3 — (tan θ − cot θ)/(tan θ + cot θ) = sin² θ − cos² θ. In 1 the tangent is b/a, 2 is sec θ cosec θ, 3 is 2 sec² θ.

``check`` puts angles in."""
from math import cos, sin, tan

PARAMS = {'power': 2}                           # 2 cosᵖ θ in statement 3
ANSWER = '4'
VARIANTS = [{'power': -2}]


def solve(power=2):
    return '3, 4' if power == -2 else '4'


def check(power=2):
    good = [True] * 5
    for t in (0.3, 0.8, 2.0, 4.1):
        s, c, w = sin(t), cos(t), tan(t)
        a, b = 3 * c, 3 * s
        v = (w - a / b, w + 1 / w - 1 / c ** 2, 1 / (1 - s) + 1 / (1 + s) - 2 * c ** power, 2 * s * s - 1 - (w - 1 / w) / (w + 1 / w), (1 - c) / s - 1 + 1 / w)
        good = [g and abs(x) < 1e-9 for g, x in zip(good, v)]
    return ', '.join(str(i) for i, g in enumerate(good, 1) if g)
