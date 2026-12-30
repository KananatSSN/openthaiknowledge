"""ข้อ 21 — z₁ = cis 72°, z₂ = cis 45°, z₃ = cis(−36°): 2 · 117° + 36° = 270°, so the value is −i.

``check`` multiplies the numbers; s is the sign in z₃."""
from math import cos, pi, sin

PARAMS = {'s': -1}
ANSWER = (0, -1)
VARIANTS = [{'s': 1}]


def solve(s=-1):
    t = (234 - s * 36) * pi / 180
    return round(cos(t), 12) + 0.0, round(sin(t), 12) + 0.0


def check(s=-1):
    a, b = complex(sin(pi / 10), cos(pi / 10)), complex(cos(pi / 4), cos(pi / 4))
    w = (a * b) ** 2 / complex(cos(pi / 5), s * sin(pi / 5))
    return round(w.real, 9) + 0.0, round(w.imag, 9) + 0.0
