"""ข้อ 1.13 — the slant through D rises at 180 − 135 = 45°; AB and CD lean back at 5a from the horizontal, and at D the gap to the
slant's extension is 4a, so 5a + 4a = 180 − 45 and a = 15.

The answer is a. The angles are read from the figure as the transcript describes it. ``check`` builds the lines in coordinates and
bisects a."""

PARAMS = {'ang': 135.0}
ANSWER = 15.0
VARIANTS = [{'ang': 126.0}, {'ang': 144.0}, {'ang': 153.0}]
TOL = 1e-9


def solve(ang=135.0):
    return ang / 9


def check(ang=135.0):
    import math
    slant = 180 - ang
    def gap(a):
        dc = 180 - 5 * a                                        # CD parallel to AB
        return (dc - slant) - 4 * a
    lo, hi = 0.0, 180.0 / 9
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if gap(m) > 0 else (lo, m)
    d = math.radians(180 - 5 * lo)
    s = math.radians(slant)
    assert abs(math.degrees(math.acos(math.cos(d) * math.cos(s) + math.sin(d) * math.sin(s))) - 4 * lo) < 1e-6
    return lo
