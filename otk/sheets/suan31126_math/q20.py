"""ข้อ 20 — 74.4° of 900 pupils is 186 actors.

The answer is the actors. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'n': 900, 'deg': (744, 10)}
ANSWER = 186
VARIANTS = [{'n': 1800}, {'deg': (72, 1)}, {'n': 600, 'deg': (90, 1)}]


def solve(n=900, deg=(744, 10)):
    v = Fraction(*deg) * n / 360
    return int(v) if v.denominator == 1 else float(v)


def check(n=900, deg=(744, 10)):
    v = deg[0] / deg[1] / 360 * n
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
