"""ข้อ 24 — 2s² − 3s + 1 = 0 gives sin θ = 1 or ½, and cos 2θ = −1 or ½.

``check`` goes round the circle degree by degree, adding the area in strips."""
from math import cos, pi, sin

PARAMS = {'c': 3}                               # ∫(4x − c)dx
ANSWER = '-1, 0.5'
VARIANTS = [{'c': 2}, {'c': 4}]


def solve(c=3):
    # 2 − c = 2s² − cs, one root 1 and the other c/2 − 1
    return ', '.join(f'{v:g}' for v in sorted({-1.0, 1 - 2 * (c / 2 - 1) ** 2}))


def check(c=3):
    out = set()
    for d in range(360):
        s = sin(d * pi / 180)
        w = (1 - s) / 10
        if abs(sum((4 * (s + (i + 0.5) * w) - c) * w for i in range(10))) < 1e-9:
            out.add(round(cos(2 * d * pi / 180), 9) + 0)
    return ', '.join(f'{v:g}' for v in sorted(out))
