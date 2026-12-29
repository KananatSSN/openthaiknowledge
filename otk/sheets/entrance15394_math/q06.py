"""ข้อ 6 — |x| = cos x at x ≈ ±0.739, and both lie in [−π/2, 3π/8] only.

``check`` looks for every sign change between −4 and 4."""
from math import cos, pi, sin

PARAMS = {'k': 1}                               # y₂ = cos kx
ANSWER = '1'
VARIANTS = [{'k': 4}]
_O = ((-pi / 2, 3 * pi / 8), (-pi / 8, 3 * pi / 8), (-pi, pi / 8), (0, pi))


def _pick(r):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if all(a <= x <= b for x in r))


def solve(k=1):
    x = 0.5 / k
    for _ in range(50):                         # Newton's method
        x -= (x - cos(k * x)) / (1 + k * sin(k * x))
    return _pick((x, -x))


def check(k=1):
    v = [(j + 0.5) / 500 for j in range(-2000, 2000)]
    return _pick([a for a, b in zip(v, v[1:]) if (abs(a) - cos(k * a)) * (abs(b) - cos(k * b)) < 0])
