"""ข้อ 20 — 2c² + c − 1 = 0 gives cos θ = 1/2 or −1: π/3 + π.

``check`` tests whole degrees."""
from math import cos, pi

PARAMS = {'k': 1}
ANSWER = 4.1887902047863905                     # 4π/3
VARIANTS = [{'k': -1}]


def solve(k=1):
    # 2c² + kc − 1 = 0, k = ±1: c = k/2 or −k
    return (pi / 3 + pi) if k == 1 else (2 * pi / 3 + 0)


def check(k=1):
    good = [d for d in range(181) if d != 90 and abs(2 * cos(d * pi / 180) + k - 1 / cos(d * pi / 180)) < 1e-9]
    return sum(good) * pi / 180
