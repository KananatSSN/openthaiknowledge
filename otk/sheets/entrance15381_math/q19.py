"""ข้อ 19 — θ is in the third quadrant with cos θ = −√3/2: tan θ = 1/√3 and sec θ = −2/√3.

``check`` finds θ by halving."""
from math import cos, pi, sin, sqrt, tan

PARAMS = {'s': -0.5}
ANSWER = 1.7320508075688772
VARIANTS = [{'s': -0.6}, {'s': 0.5}]


def solve(s=-0.5):
    c = -sqrt(1 - s * s)
    return (s - 1) / c


def check(s=-0.5):
    lo, hi = pi / 2 + 1e-9, 3 * pi / 2 - 1e-9
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if sin(t) > s else (lo, t)
    return tan(lo) - 1 / cos(lo)
