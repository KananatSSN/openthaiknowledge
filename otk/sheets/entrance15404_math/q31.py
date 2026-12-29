"""ข้อ 31 — Any two objects make 100 m, so each has PA + PB = 50: an ellipse with a = 25, c = 20, b = 15. Above ก. the height is b²/a = 9.
The nearest object may be 5 m away; at the height 6√6, x = ±5, that is 15 or 25 from L₂; two objects can be 50 m apart.

``check`` walks round the ellipse with ก. at (0, 0) and ข. at (40, 0)."""
from math import cos, dist, hypot, pi, sin, sqrt

PARAMS = {'apart': 40}
ANSWER = '2'
VARIANTS = [{'apart': 30}]


def solve(apart=40):
    c = apart / 2
    b2 = 625 - c * c
    x = 25 * sqrt(1 - 216 / b2)
    t = (25 - c >= 6, b2 / 25 == 9, sorted((abs(c - x), c + x)) == sorted((10 * sqrt(2), 40 - 10 * sqrt(2))), 50 <= 48)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'


def check(apart=40):
    c = apart / 2
    b = sqrt(625 - c * c)
    P = [(c + 25 * cos(k * pi / 3000), b * sin(k * pi / 3000)) for k in range(6000)]
    if any(abs(hypot(*p) + dist(p, (apart, 0)) - 50) > 1e-9 for p in P):
        return None
    one = min(hypot(*p) for p in P) >= 6
    above = [abs(y) for x, y in P if abs(x) < 0.03]
    two = bool(above) and all(abs(y - 9) < 0.05 for y in above)
    near = [abs(x) for x, y in P if abs(y - 6 * sqrt(6)) < 0.005]
    three = bool(near) and all(min(abs(v - 10 * sqrt(2)), abs(v - 40 + 10 * sqrt(2))) < 0.1 for v in near)
    four = max(x for x, y in P) - min(x for x, y in P) <= 48
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v) or '5'
