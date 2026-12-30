"""ข้อ 17 — With ∠DBE = t: ∠BAD = 14° + t and ∠BED = 28° + t. The law of sines with BE = CA gives sin(28° + t) = cos(14° + t), so 42° + 2t = 90° and t = 24°.

``check`` moves C until BE = CA; e is the 14."""
from math import atan2, degrees, hypot, radians, tan

PARAMS = {'e': 14}
ANSWER = 24
TOL = 1e-6
VARIANTS = [{'e': 10}]


def solve(e=14):
    return (90 - 3 * e) / 2


def check(e=14):
    # A = (0, 0), B = (1, 0), C = (0, c); E is on the line y = cx with the angle e at B
    m = tan(radians(e))
    lo, hi = m, 3.0
    for _ in range(200):
        c = (lo + hi) / 2
        x = m / (c + m)
        lo, hi = (c, hi) if hypot(1 - x, c * x) > c else (lo, c)
    return degrees(atan2(c, 1)) - e

