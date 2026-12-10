"""ข้อ 2.11 — balls stacked in a cone touch it and each other, so their radii form a geometric sequence: r = 12²/20 = 7.2.

The answer is r. ``check`` finds the cone's angle from the two big balls and bisects r along the axis."""

PARAMS = {'r1': 20, 'r2': 12}
ANSWER = 7.2
VARIANTS = [{'r2': 15}, {'r1': 30}, {'r1': 25, 'r2': 10}]
TOL = 1e-9


def solve(r1=20, r2=12):
    return r2 * r2 / r1


def check(r1=20, r2=12):
    s = (r1 - r2) / (r1 + r2)                    # sine of the half-angle
    d = lambda r: r / s                           # apex to centre
    lo, hi = 1e-9, r2
    for _ in range(200):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if d(r2) - d(r) > r2 + r else (lo, r)
    return lo
