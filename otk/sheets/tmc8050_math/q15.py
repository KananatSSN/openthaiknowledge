"""ข้อ 15 — With BC = 1: M = (2, 1/3), N = (4/3, 1), so sin MAN = (14/9)/((√37/3)(5/3)) = 14/(5√37).

``check`` subtracts the angles of AM and AN; w is AB/BC."""
from math import atan2, hypot, sin

PARAMS = {'w': 2}
ANSWER = 14 / (5 * 37 ** 0.5)
VARIANTS = [{'w': 3}]


def solve(w=2):
    return (7 * w / 9) / (hypot(w, 1 / 3) * hypot(2 * w / 3, 1))


def check(w=2):
    return sin(atan2(1, w - w / 3) - atan2(1 / 3, w))
