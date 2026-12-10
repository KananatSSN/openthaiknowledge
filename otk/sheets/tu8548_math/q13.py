"""ข้อ 13 — A is 120/√3 = 40√3 from the tower along A's bank and B is 120 m from it, so the width is √(120² − 4800) = 40√6.

The answer is the width in metres. A and B are read as directly across from each other, as the transcript does. ``check`` finds
the width by bisection."""

PARAMS = {'h': 120, 'a': 60, 'b': 45}
ANSWER = 97.97958971132712
VARIANTS = [{'h': 90}, {'b': 30}, {'a': 75}]
TOL = 1e-6
NOTE = '40√6 ≈ 97.98 m.'


def solve(h=120, a=60, b=45):
    import math
    da = h / math.tan(math.radians(a))
    db = h / math.tan(math.radians(b))
    return math.sqrt(db * db - da * da)


def check(h=120, a=60, b=45):
    import math
    da = h / math.tan(math.radians(a))
    lo, hi = 0.0, 1e6
    for _ in range(300):
        w = (lo + hi) / 2
        ang = math.degrees(math.atan2(h, math.hypot(w, da)))
        if ang > b:
            lo = w
        else:
            hi = w
    return lo
