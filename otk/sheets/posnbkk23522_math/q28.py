"""ข้อ 28 — with small wheels (radius 1, gaps 1) centred at x = −3, 0, 3 and each big wheel (R = 3 + 2√2) touching the vertical through x = ±4
and the line y = 1, the belt's common tangent leaves the big wheel at 255°: arcs of 165° on each big wheel and 15° on each outer small
wheel, total 2(165R + 15)·π/180 = π(17 + 11√2)/3.

The answer is the arc length for R = p + q√2, small radius r and gap g. ``check`` finds the tangent direction by scanning."""

PARAMS = {'p': 3, 'q': 2, 'r': 1.0, 'g': 1.0}
ANSWER = 34.0929291435895
VARIANTS = [{'g': 2.0}, {'p': 5, 'q': 1}, {'r': 2.0, 'g': 1.0}]
TOL = 1e-6
NOTE = "The wheels' positions are read from the figure as the transcript describes them; this model reproduces the transcript's answer."


def solve(p=3, q=2, r=1.0, g=1.0):
    import math
    R = p + q * math.sqrt(2)
    P1 = (-(3 * r + g) - R, r + R)               # outer edge of the outer small wheel is at x = -(3r + g)
    P2 = (-(2 * r + g), 0.0)
    dx, dy = P1[0] - P2[0], P1[1] - P2[1]
    d = math.hypot(dx, dy)
    alpha = math.degrees(math.atan2(dy, dx))
    th = alpha - math.degrees(math.acos((R - r) / d))
    big = th + 90
    small = 90 - th
    return 2 * (R * big + r * small) * math.pi / 180


def check(p=3, q=2, r=1.0, g=1.0):
    import math
    R = p + q * math.sqrt(2)
    xo = 3 * r + g
    P1 = (-xo - R, r + R)
    P2 = (-(2 * r + g), 0.0)
    f = lambda th: (math.cos(th) * P1[0] + math.sin(th) * P1[1] - R) - (math.cos(th) * P2[0] + math.sin(th) * P2[1] - r)
    roots = []
    N = 100000
    for i in range(N):
        a, b = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
        if f(a) * f(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
            roots.append(a)
    th = min(roots, key=lambda t: abs(t - math.pi / 2))   # the lower-left tangent: normal pointing up-right
    tp = th + math.pi                                       # tangent points sit at angle th + 180°
    big = tp - math.pi / 2                                  # from the top (90°) counter-clockwise
    small = 3 * math.pi / 2 - tp                            # on to the bottom (270°)
    return 2 * (R * big + r * small)
