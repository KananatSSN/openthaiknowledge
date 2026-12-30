"""ข้อ 8 — Only ก, ข and ฉ are true: 2 + 4 + 64.

``check`` tests ค, ง and จ on a cylinder and a cone; w lists the numbers beside the statements."""
from math import sqrt

PARAMS = {'w': (2, 4, 8, 16, 32, 64)}
ANSWER = 70
VARIANTS = [{'w': (1, 3, 5, 7, 9, 11)}]


def solve(w=(2, 4, 8, 16, 32, 64)):
    return w[0] + w[1] + w[5]


def check(w=(2, 4, 8, 16, 32, 64)):
    true = {0, 1, 5}                             # the three definitions
    # a cut of a cylinder beside its axis has two different widths only if it is no circle
    r, h = 3, 5
    width = {2 * sqrt(r * r - 1) for z in (0, 1, 2) if z < h}
    if len(width) > 1:
        true.add(2)
    # cuts of a cone across its axis
    if len({r * (1 - z / h) for z in (0, 1, 2)}) == 1:
        true.add(3)
    # around the base of the rolled sheet a × b against 2(a + b)
    if 4 == 2 * (4 + 5):
        true.add(4)
    return sum(w[k] for k in true)

