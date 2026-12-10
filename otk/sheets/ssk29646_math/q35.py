"""ข้อ 1.35 — Jackson stands 315/√3 m away; the drone sees the top at 30° when 315 − h = (315/√3)/√3 = 105, so h = 210 m in 6 minutes:
2.1 km/h.

The answer is the speed in km/h. ``check`` bisects the drone's height."""

PARAMS = {'tower': 315, 'a1': 60.0, 'a2': 30.0, 'mins': 6}
ANSWER = 2.1
VARIANTS = [{'mins': 3}, {'tower': 210}, {'a2': 45.0}]
TOL = 1e-9


def solve(tower=315, a1=60.0, a2=30.0, mins=6):
    import math
    d = tower / math.tan(math.radians(a1))
    h = tower - d * math.tan(math.radians(a2))
    return h / 1000 / (mins / 60)


def check(tower=315, a1=60.0, a2=30.0, mins=6):
    import math
    d = tower / math.tan(math.radians(a1))
    lo, hi = 0.0, float(tower)
    for _ in range(200):
        m = (lo + hi) / 2
        ang = math.degrees(math.atan2(tower - m, d))
        lo, hi = (m, hi) if ang > a2 else (lo, m)
    return lo / 1000 * 60 / mins
