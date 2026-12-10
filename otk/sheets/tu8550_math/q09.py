"""ข้อ 9 — adjacent circles (centres 7√2 apart, both through the middle) overlap in a lens of 2(¼πr² − ½r²) = 28; four lenses make 112.

The answer is the shaded area (π = 22/7). ``check`` measures each lens as two circular segments from the chord."""

from fractions import Fraction

PARAMS = {'r': 7, 'pi': (22, 7)}
ANSWER = 112
VARIANTS = [{'r': 14}, {'r': 21}, {'pi': (314, 100)}]
TOL = 1e-6


def solve(r=7, pi=(22, 7)):
    p = Fraction(*pi)
    v = 4 * 2 * (p * r * r / 4 - Fraction(r * r, 2))
    return int(v) if v.denominator == 1 else float(v)


def check(r=7, pi=(22, 7)):
    import math
    # intersections: the origin and (r, r)
    chord = math.dist((0.0, 0.0), (float(r), float(r)))
    theta = 2 * math.asin(chord / (2 * r))
    theta *= (pi[0] / pi[1]) / math.pi
    seg = r * r / 2 * (theta - math.sin(2 * math.asin(chord / (2 * r))))
    v = 4 * 2 * seg
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
