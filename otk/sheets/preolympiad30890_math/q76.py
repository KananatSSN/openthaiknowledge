"""ข้อ 76 — ∠CAD = ∠CBD = 40°, ∠ADC = 72°, so ∠ACB = ∠ADB = 36° and 80 − 36 = 44°.

``check`` works with arcs."""
from fractions import Fraction

PARAMS = {'acd': 68, 'cbd': 40}
ANSWER = 44
VARIANTS = [{'acd': 60}, {'cbd': 50}, {'acd': 75, 'cbd': 35}]


def solve(acd=68, cbd=40):
    return 2 * cbd - Fraction(180 - acd - cbd, 2)


def check(acd=68, cbd=40):
    arc_ad, arc_cd = 2 * acd, 2 * cbd
    arc_abc = 360 - arc_ad - arc_cd              # halved by B, as BD bisects ∠ADC
    arc_ab = Fraction(arc_abc, 2)
    return arc_cd - arc_ab / 2
