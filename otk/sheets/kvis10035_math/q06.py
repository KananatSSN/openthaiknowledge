"""ข้อ 6 — bridges 11–14 at 0, 20, 40, 60 m along the river (width 50 m); the house 300 m north of bridge 11, the school 150 m south of
bridge 14. Reflecting, the straight line from house to school crosses at t = 60·300/450 = 40 (bridge 13), so the shortest route is
50 + √(60² + 450²) = 50 + 30√229 ≈ 503.98 m.

The answer is the length. ``solve`` uses the straight line when it meets a bridge (else the better neighbouring bridge); ``check`` tries
every bridge.
"""

import math

PARAMS = {"house": 300, "school": 150, "gap": 20, "n": 4, "width": 50}
ANSWER = 50 + 30 * math.sqrt(229)
VARIANTS = [{"house": 200}, {"school": 450}, {"gap": 10, "n": 7}]
TOL = 1e-9
NOTE = "The recollected numbers are not round, as the transcriber notes; the bridges are read as 0, 20, 40, 60 m from bridge 11."


def _via(t, house, school, span, width):
    return math.hypot(t, house) + width + math.hypot(span - t, school)


def solve(house=300, school=150, gap=20, n=4, width=50):
    span = gap * (n - 1)
    t = span * house / (house + school)
    if abs(t / gap - round(t / gap)) < 1e-12:
        return width + math.hypot(span, house + school)
    lo = math.floor(t / gap) * gap
    return min(_via(lo, house, school, span, width), _via(lo + gap, house, school, span, width))


def check(house=300, school=150, gap=20, n=4, width=50):
    span = gap * (n - 1)
    return min(_via(j * gap, house, school, span, width) for j in range(n))
