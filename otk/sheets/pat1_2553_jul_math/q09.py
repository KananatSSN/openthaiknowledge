"""ข้อ 9 — AB = √10, BC = √90 = 3·AB, so C = (−1, 2) ± 3(1, 3) = (2, 11) or (−4, −7). 8x + y − 27 = 0 holds (2, 11): choice 2.

``hyp2`` is AC². The answer lists the lines through a possible C. ``check`` puts the two circles together."""
import math

PARAMS = {'hyp2': 100}
ANSWER = (2,)
VARIANTS = [{'hyp2': 50}, {'hyp2': 20}, {'hyp2': 170}]
LINES = ((1, 8, -27), (8, 1, -27), (4, -5, 3), (-5, 4, 3))


def pick(points):
    return tuple(i for i, (a, b, c) in enumerate(LINES, 1) if any(abs(a * x + b * y + c) < 1e-7 for x, y in points))


def solve(hyp2):
    t = math.sqrt((hyp2 - 10) / 10)
    return pick([(-1 + s * t, 2 + 3 * s * t) for s in (1, -1)])


def check(hyp2):
    # C on the circle about A with radius AC, seen at the angle whose cosine is AB/AC
    r, turn = math.sqrt(hyp2), math.acos(math.sqrt(10 / hyp2))
    base = math.atan2(2 - 3, -1 + 4)
    return pick([(-4 + r * math.cos(base + s * turn), 3 + r * math.sin(base + s * turn)) for s in (1, -1)])
