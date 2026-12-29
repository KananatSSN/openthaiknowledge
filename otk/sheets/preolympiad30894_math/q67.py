"""ข้อ 67 — ∠EFC = 70°, so ∠AFC = 110° and the opposite angle ABC is 70°. The centre O is not needed.

``check`` follows the arcs: ∠AFC stands on the arc ABC of 220°."""

PARAMS = {'edc': 110}
ANSWER = 70
VARIANTS = [{'edc': 100}, {'edc': 125}, {'edc': 116}]


def solve(edc=110):
    return 180 - (180 - (180 - edc))


def check(edc=110):
    arc_efc_side = 360 - 2 * edc                 # arc EDC of the big circle, seen from F
    efc = arc_efc_side / 2
    arc_abc = 2 * (180 - efc)
    return (360 - arc_abc) / 2
