"""ข้อ 93 — ∠ADC = 90° gives ∠ACD = 65°, and ∠ABD stands on the same arc AD: 65°.

``check`` works with arcs."""

PARAMS = {'cad': 25}
ANSWER = 65
VARIANTS = [{'cad': 40}, {'cad': 18}, {'cad': 33}]


def solve(cad=25):
    return 90 - cad


def check(cad=25):
    arc_cd = 2 * cad
    return (180 - arc_cd) / 2
