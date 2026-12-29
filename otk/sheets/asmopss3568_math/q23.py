"""ข้อ 23 — dS/dt = 8πr·r′ and dV/dt = 4πr²·r′, so dS/dt = 2·15/50.

``check`` compares the surfaces shortly before and after."""
from math import pi

PARAMS = {'r': 50}
ANSWER = 0.6
VARIANTS = [{'r': 25}]
TOL = 1e-6


def solve(r=50):
    return 2 * 15 / r


def check(r=50):
    def surface(t):
        radius = ((4 / 3 * pi * r ** 3 + 15 * t) * 3 / 4 / pi) ** (1 / 3)
        return 4 * pi * radius ** 2
    return (surface(0.5) - surface(-0.5)) / 1
