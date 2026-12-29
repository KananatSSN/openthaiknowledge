"""ข้อ 43 — |v| = 5, so 4 + 10 + 25 = 39.

``check`` finds |v| by halving and adds the vectors."""
from math import cos, hypot, pi, sin

PARAMS = {'dot': 5}
ANSWER = 6.244997998398398
VARIANTS = [{'dot': 3}, {'dot': 2}]


def solve(dot=5):
    return (4 + 2 * dot + dot * dot) ** 0.5     # |v| = dot/(2 · ½)


def check(dot=5):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if 2 * r * cos(pi / 3) < dot else (lo, r)
    return hypot(2 + lo * cos(pi / 3), lo * sin(pi / 3))
