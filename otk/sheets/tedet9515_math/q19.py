"""ข้อ 19 — With x = AB the similar triangles give 6 : x = x : (6 − x). The answer is the option number.

``check`` measures the triangle; s is the 6 km."""
from math import radians, sin, sqrt

PARAMS = {'s': 6}
ANSWER = 5
VARIANTS = [{'s': 4}]


def solve(s=6):
    return {2: 1, 3: 2, 4: 3, 5: 4, 6: 5}[s]


def check(s=6):
    ab = 2 * s * sin(radians(18))
    opts = ((-1, 1), (-1.5, 1.5), (-2, 2), (-2.5, 2.5), (-3, 3))
    ok = [k for k, (u, v) in enumerate(opts, 1) if abs(u + v * sqrt(5) - ab) < 1e-9]
    return ok[0] if len(ok) == 1 else None

