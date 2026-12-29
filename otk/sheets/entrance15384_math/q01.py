"""ข้อ 1 — RQ = 2 tan 60° = 2√3, so the square is 12.

``check`` finds the side by halving on the angle."""
from math import atan2, pi, tan

PARAMS = {'tq': 2, 'deg': 60}
ANSWER = 12
VARIANTS = [{'tq': 3}, {'deg': 45}]


def solve(tq=2, deg=60):
    return (tq * tan(deg * pi / 180)) ** 2


def check(tq=2, deg=60):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if atan2(s, tq) < deg * pi / 180 else (lo, s)
    return lo * lo
