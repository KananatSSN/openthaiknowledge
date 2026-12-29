"""ข้อ 25 — Equal chords: (x₁ − x₂)² + (y₁ − y₂)² = (1 − x₃)² + y₃² gives x₃ = x₁x₂ + y₁y₂.

``check`` tests several arcs."""
from math import cos, sin

PARAMS = {'s': -1}                              # cos(α + sβ)
ANSWER = '2'
VARIANTS = [{'s': 1}]


def solve(s=-1):
    return '2' if s == -1 else '1'


def check(s=-1):
    ok = {'1', '2', '3', '4'}
    for a, b in ((2.9, 1.8), (1.1, 0.4), (4, 2.5)):
        p, q, r, t = cos(b), sin(b), cos(a), sin(a)
        for i, v in enumerate((p * r - q * t, p * r + q * t, p * q + r * t, p * q - r * t), 1):
            if abs(v - cos(a + s * b)) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok))
