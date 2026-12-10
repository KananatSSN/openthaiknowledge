"""ข้อ 13 — the centre disc together with the six lenses between neighbouring outer circles covers exactly 2πr²: 2 × (22/7) × 196 =
1232 cm².

The answer is the shaded area with π = 22/7. The shading is read as the transcript describes it. ``check`` counts grid points with
numpy and rescales π to 22/7."""

from fractions import Fraction

PARAMS = {'r': 14}
ANSWER = 1232
VARIANTS = [{'r': 7}, {'r': 21}, {'r': 28}]
NOTE = 'The shaded parts are the centre disc and the six lenses between neighbouring outer circles.'


def solve(r=14):
    v = 2 * Fraction(22, 7) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(r=14):
    import math
    import numpy as np
    n = 1601
    g = np.linspace(-2 * r, 2 * r, n)
    X, Y = np.meshgrid(g, g)
    cs = [(r * math.cos(k * math.pi / 3), r * math.sin(k * math.pi / 3)) for k in range(6)]
    ins = [(X - a) ** 2 + (Y - b) ** 2 <= r * r for a, b in cs]
    shade = X ** 2 + Y ** 2 <= r * r
    for k in range(6):
        shade = shade | (ins[k] & ins[(k + 1) % 6])
    area = shade.sum() * (g[1] - g[0]) ** 2 * (22 / 7) / math.pi
    return int(round(area))
