"""ข้อ 40 — cross-multiplied, the equation holds at 20°, 30°, 60°, 140°, 210°, 260°; 30°, 60°, 210° make a denominator zero, so the
solutions are 20°, 140°, 260°, summing to 420°.

The answer is the sum in degrees over [0°, hi). ``solve`` scans the cross-multiplied form; ``check`` scans the simplified form
cos 3x − ½ = cos(2x + 60°) + cos(x + 60°) and tests the original fractions."""

PARAMS = {'hi': 360}
ANSWER = 420.0
VARIANTS = [{'hi': 180}, {'hi': 720}, {'hi': 540}]
TOL = 1e-4


def solve(hi=360):
    import math
    r = math.radians
    s3 = math.sqrt(3)
    F_ = lambda x: (2 * math.cos(2 * r(x)) - 1) * (2 * math.cos(r(x)) - 1) - (2 * math.sin(r(x)) - s3) * (2 * math.sin(2 * r(x)) - s3)
    total = 0.0
    xs = [-0.00037 + i * 0.001 for i in range(hi * 1000 + 1)]
    for lo, up in zip(xs, xs[1:]):
        if (F_(lo) > 0) != (F_(up) > 0):
            for _ in range(80):
                m = (lo + up) / 2
                lo, up = (m, up) if (F_(m) > 0) == (F_(lo) > 0) else (lo, m)
            if 0 <= lo < hi and abs(2 * math.sin(2 * r(lo)) - s3) > 1e-6 and abs(2 * math.cos(r(lo)) - 1) > 1e-6:
                total += lo
    return round(total, 6)


def check(hi=360):
    import math
    r = math.radians
    G = lambda x: math.cos(3 * r(x)) - 0.5 - math.cos(r(2 * x + 60)) - math.cos(r(x + 60))
    total = 0.0
    xs = [-0.00071 + i * 0.0007 for i in range(int(hi / 0.0007) + 3)]
    for lo, up in zip(xs, xs[1:]):
        if (G(lo) > 0) != (G(up) > 0):
            for _ in range(80):
                m = (lo + up) / 2
                lo, up = (m, up) if (G(m) > 0) == (G(lo) > 0) else (lo, m)
            d1, d2 = 2 * math.sin(2 * r(lo)) - math.sqrt(3), 2 * math.cos(r(lo)) - 1
            if 0 <= lo < hi and abs(d1) > 1e-6 and abs(d2) > 1e-6:
                assert abs((2 * math.cos(2 * r(lo)) - 1) / d1 - (2 * math.sin(r(lo)) - math.sqrt(3)) / d2) < 1e-6
                total += lo
    return round(total, 6)
