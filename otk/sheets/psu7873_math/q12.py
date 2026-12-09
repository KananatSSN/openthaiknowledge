"""ข้อ 12 — a third of the circle rolls into a cone with base radius L/3 (L the slant), so cos A = h/L = √(1 − 1/9) = 2√2/3.

The answer is cos A. ``k`` is the sector's share. ``check`` measures the rolled cone."""

PARAMS = {'k': (1, 3)}
ANSWER = 2 * 2 ** 0.5 / 3
VARIANTS = [{'k': (1, 2)}, {'k': (2, 3)}, {'k': (1, 4)}]
TOL = 1e-12


def solve(k=(1, 3)):
    import math
    f = k[0] / k[1]
    return math.sqrt(1 - f * f)


def check(k=(1, 3)):
    import math
    L = 5.0
    arc = 2 * math.pi * L * k[0] / k[1]
    r = arc / (2 * math.pi)
    h = math.sqrt(L * L - r * r)
    return h / L
