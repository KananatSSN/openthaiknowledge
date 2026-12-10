"""ข้อ 11 — n(n + 1)/2 = 1485 gives n = 54, and the alternating square sum to an even n is −n(n + 1)/2 = −1485.

The answer is the sum. ``check`` adds term by term."""

PARAMS = {'tri': 1485}
ANSWER = -1485
VARIANTS = [{'tri': 1540}, {'tri': 55}, {'tri': 5050}]


def solve(tri=1485):
    import math
    n = (math.isqrt(8 * tri + 1) - 1) // 2
    assert n * (n + 1) // 2 == tri
    return (-1) ** (n + 1) * tri


def check(tri=1485):
    n, s = 0, 0
    while s < tri:
        n += 1
        s += n
    return sum((-1) ** (k + 1) * k * k for k in range(1, n + 1))
