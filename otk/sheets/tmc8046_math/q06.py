"""ข้อ 6 — The side is 9, so BC = 54 − 15 − 3 · 9 = 12 and the area is 9 · 12/2 = 54.

``check`` finds BC from the right triangle; cd is the 15 and around the perimeter."""
from math import isqrt

PARAMS = {'cd': 15, 'around': 54}
ANSWER = 54
VARIANTS = [{'cd': 41, 'around': 108}]


def solve(cd=15, around=54):
    return 9 * (around - cd - 27) / 2


def check(cd=15, around=54):
    bc = isqrt(cd * cd - 81)
    assert bc * bc + 81 == cd * cd and 9 + bc + cd + 9 + 9 == around
    return bc * 9 / 2

