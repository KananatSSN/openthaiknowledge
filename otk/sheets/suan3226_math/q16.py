"""ข้อ 16 — 1 + 2 + … + n = 190 when n = 19.

The answer is the place. ``check`` adds term by term."""

PARAMS = {'v': 190}
ANSWER = 19
VARIANTS = [{'v': 66}, {'v': 210}, {'v': 78}]


def solve(v=190):
    import math
    n = (math.isqrt(8 * v + 1) - 1) // 2
    assert n * (n + 1) // 2 == v
    return n


def check(v=190):
    s, n = 0, 0
    while s < v:
        n += 1
        s += n
    return n if s == v else None
