"""ข้อ 7 — the camera is 1 m up: looking down 30° from x metres reaches the foot, so x = √3; looking up 60° from 2x metres reaches the
top, 2√3 · √3 = 6 m above the camera: 7 m.

The answer is the height. ``check`` bisects the downward ray onto the ground and then follows the upward ray."""

PARAMS = {'h0': 1.0, 'up': 60.0, 'down': 30.0}
ANSWER = 7.0
VARIANTS = [{'down': 45.0}, {'up': 45.0}, {'h0': 2.0}]
TOL = 1e-6


def solve(h0=1.0, up=60.0, down=30.0):
    import math
    x = h0 / math.tan(math.radians(down))
    return h0 + 2 * x * math.tan(math.radians(up))


def check(h0=1.0, up=60.0, down=30.0):
    import math
    lo, hi = 0.0, 1000.0
    for _ in range(200):
        m = (lo + hi) / 2
        y = h0 - m * math.tan(math.radians(down))       # height of the downward ray at the tower
        lo, hi = (m, hi) if y > 0 else (lo, m)
    x = lo
    ang = math.radians(up)
    return h0 + math.sin(ang) * (2 * x / math.cos(ang))
