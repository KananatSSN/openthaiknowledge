"""ข้อ 7 — lateral area πrl = 2.6π with r = 1 gives l = 2.6 and h = 2.4; the cone's volume 0.8π recast on a base of radius 1 stands 0.8
inches.

The answer is the cylinder's height. ``check`` slices the cone into discs."""

PARAMS = {'r': 1.0, 'lat': 2.6, 'R': 1.0}
ANSWER = 0.8
VARIANTS = [{'lat': 5.0}, {'R': 0.5}, {'r': 3.0, 'lat': 15.0, 'R': 2.0}]
TOL = 1e-6


def solve(r=1.0, lat=2.6, R=1.0):
    slant = lat / r
    h = (slant * slant - r * r) ** 0.5
    return r * r * h / 3 / (R * R)


def check(r=1.0, lat=2.6, R=1.0):
    slant = lat / r
    h = (slant * slant - r * r) ** 0.5
    n = 100000
    vol = sum((r * (1 - (i + 0.5) / n)) ** 2 * (h / n) for i in range(n))
    return vol / (R * R)
