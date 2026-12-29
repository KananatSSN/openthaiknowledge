"""ข้อ 23 — a − 1 = −½·√2·√(a² + 2) needs a < 1, so a = 0; u ⊥ w gives b = 1 and a + 3b = 3.

Squaring also gives a = 4, whose angle is 60°. ``check`` halves an interval on the angle."""
import math

PARAMS = {'angle': 120, 'k': 3}
ANSWER = 3
VARIANTS = [{'angle': 60}, {'k': 5}, {'angle': 90}]


def solve(angle=120, k=3):
    c = round(math.cos(math.radians(angle)), 12)
    p, q = 1 - 2 * c * c, 1 - 4 * c * c          # p·a² − 2a + q = 0
    d = math.sqrt(1 - p * q)
    a = next(a for a in ((1 + d) / p, (1 - d) / p) if (a - 1) * c >= 0 and (c or a == 1))
    return a + k


def check(angle=120, k=3):
    def between(a):
        return math.degrees(math.acos((a - 1) / math.sqrt(2 * (a * a + 2))))
    lo, hi = -1.0, 100.0                         # the angle falls as a grows
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if between(mid) > angle else (lo, mid)
    return lo + k                                # b = 1
