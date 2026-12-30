"""ข้อ 13 — 2a² + 2(a + 1)² − 1 = (2a + 1)² with a = 6172839: 12345679.

``check`` takes the square root exactly; a is the smaller number."""
from math import isqrt

PARAMS = {'a': 6172839}
ANSWER = 12345679
VARIANTS = [{'a': 1234}]


def solve(a=6172839):
    return 2 * a + 1


def check(a=6172839):
    v = 2 * a * a + 2 * (a + 1) ** 2 - 1
    assert isqrt(v) ** 2 == v
    return isqrt(v)

