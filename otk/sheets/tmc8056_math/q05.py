"""ข้อ 5 — QT = QA and RT = RB, so the perimeter is PA + PB = 42.

``check`` builds a circle and a third tangent with coordinates; t is the length PA."""
from math import atan2, cos, hypot, sin

PARAMS = {'t': 21}
ANSWER = 42
VARIANTS = [{'t': 15}]


def solve(t=21):
    return 2 * t


def check(t=21):
    r = 8.0
    d = hypot(t, r)                                          # P = (d, 0), circle around the origin
    a = atan2(t, r)                                          # the points of contact are at ±a

    def meet(u, v):                                          # tangents at the angles u and v
        k = r / cos((u - v) / 2)
        return k * cos((u + v) / 2), k * sin((u + v) / 2)
    values = set()
    for m in (0.1, -0.2, 0.4):
        (x1, y1), (x2, y2) = meet(a, m), meet(-a, m)
        values.add(round(hypot(x1 - d, y1) + hypot(x2 - d, y2) + hypot(x1 - x2, y1 - y2), 6))
    assert len(values) == 1
    return values.pop()
