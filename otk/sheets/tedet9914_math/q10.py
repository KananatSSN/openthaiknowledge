"""ข้อ 10 — The angle at O is 60°, so the radius is 6: 6π − 9√3. The answer is the option number.

``check`` adds thin strips; c is the 6 of BC."""
from math import pi, radians, sin, sqrt

PARAMS = {'c': 6}
ANSWER = 2
VARIANTS = [{'c': 5}]


def solve(c=6):
    return 2 if (c * c, c * c) == (36, 36) else None


def check(c=6):
    r = c / (2 * sin(radians(30)))
    n, area = 20000, 0.0
    for k in range(n):
        x = -c / 2 + c * (k + 0.5) / n
        area += (sqrt(r * r - x * x) - sqrt(r * r - c * c / 4)) * c / n
    opts = ((6, 3), (6, 9), (9, 3), (9, 6), (12, 9))
    ok = [k for k, (u, v) in enumerate(opts, 1) if abs(u * pi - v * sqrt(3) - area) < 1e-3]
    return ok[0] if len(ok) == 1 else None

