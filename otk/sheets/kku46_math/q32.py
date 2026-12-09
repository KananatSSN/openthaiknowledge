"""ข้อ 32 — (sin A + cos A)² = 49/25 gives sin 2A = 24/25; sin 2A − cos 2A + 1 = 42/25 gives cos 2A = 7/25; so sin 2A + cos 2A + 1 =
56/25.

The answer is the value. ``solve`` squares; ``check`` finds A itself and evaluates."""

from fractions import Fraction

PARAMS = {'s1': (7, 5), 's2': (42, 25)}
ANSWER = 56 / 25
VARIANTS = [{'s1': (17, 13), 's2': (408, 169)}, {'s1': (23, 17), 's2': (368, 289)}, {'s1': (7, 5), 's2': (56, 25)}]
TOL = 1e-9


def solve(s1=(7, 5), s2=(42, 25)):
    s = Fraction(*s1)
    sin2 = s * s - 1
    cos2 = sin2 + 1 - Fraction(*s2)
    return float(sin2 + cos2 + 1)


def check(s1=(7, 5), s2=(42, 25)):
    import math
    s = s1[0] / s1[1]
    out = None
    for A in (math.pi / 4 - math.acos(s / math.sqrt(2)), math.pi / 4 + math.acos(s / math.sqrt(2))):
        if math.isclose(math.sin(2 * A) - math.cos(2 * A) + 1, s2[0] / s2[1], rel_tol=1e-9):
            out = math.sin(2 * A) + math.cos(2 * A) + 1
    return out
