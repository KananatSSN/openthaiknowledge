"""ข้อ 13 — a = −(sin 15° + cos 15°), a² = 1 + sin 30° = 3/2, a⁴ = 9/4 and b = ½ sin 30° = ¼: 2.

The angle is ``deg``. ``check`` uses the roots directly."""
import math

PARAMS = {'deg': 15}
ANSWER = 2
VARIANTS = [{'deg': 45}, {'deg': 75}, {'deg': 100}]


def solve(deg):
    s = math.sin(math.radians(2 * deg))
    return (1 + s) ** 2 - s / 2


def check(deg):
    p, q = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    a, b = -(p + q), p * q
    assert abs(p * p + a * p + b) < 1e-12 and abs(q * q + a * q + b) < 1e-12
    return a ** 4 - b
