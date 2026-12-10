"""ข้อ 31 — (sin A + cos A)² = 289/169 gives sin 2A = 120/169, so cos 2A = 239/169 − 120/169 = 119/169 and cos 2A − sin 2A + 1 = 168/169.

The answer is the value. ``solve`` squares; ``check`` finds A itself (sin A and cos A are 5/13 and 12/13 in the order the second equation
picks) and evaluates."""

from fractions import Fraction

PARAMS = {'s1': (17, 13), 's2': (239, 169)}
ANSWER = 168 / 169
VARIANTS = [{'s1': (7, 5), 's2': (31, 25)}, {'s1': (23, 17), 's2': (401, 289)}, {'s1': (7, 5), 's2': (17, 25)}]
TOL = 1e-9


def solve(s1=(17, 13), s2=(239, 169)):
    s = Fraction(*s1)
    sin2 = s * s - 1
    cos2 = Fraction(*s2) - sin2
    return float(cos2 - sin2 + 1)


def check(s1=(17, 13), s2=(239, 169)):
    import math
    s = s1[0] / s1[1]
    best = None
    for A in (math.pi / 4 - math.acos(s / math.sqrt(2)), math.pi / 4 + math.acos(s / math.sqrt(2))):
        if math.isclose(math.sin(2 * A) + math.cos(2 * A), s2[0] / s2[1], rel_tol=1e-9):
            best = math.cos(2 * A) - math.sin(2 * A) + 1
    return best
