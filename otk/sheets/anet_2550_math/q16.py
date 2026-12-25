"""ข้อ 16 — z₁ has the angle 30° and z₂ = 2i/z₁ the angle 60°: 1 + 3 + 2·√3·cos 30° = 7.

``deg`` is the 30. ``check`` computes with complex numbers."""
import cmath
import math

PARAMS = {'deg': 30}
ANSWER = 7
VARIANTS = [{'deg': 45}, {'deg': 15}, {'deg': 90}]


def solve(deg):
    return 4 + 2 * math.sqrt(3) * math.sin(math.radians(2 * deg))


def check(deg):
    t = math.radians(deg)
    z = 1 / complex(math.cos(t), -math.sin(t))
    w = 2j / z
    assert abs(abs(z) - 1) < 1e-9 and abs(cmath.phase(z) - t) < 1e-9
    return abs(z + math.sqrt(3) / 2 * w) ** 2
