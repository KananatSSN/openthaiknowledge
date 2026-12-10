"""ข้อ 16 — figure n is a (n + 2) × 3 grid with n black tiles in the middle row: 3(n + 2) − n = 2n + 6 white, 206 for 100 black.

The answer is the white tiles. ``check`` builds the grid."""

PARAMS = {'black': 100}
ANSWER = 206
VARIANTS = [{'black': 50}, {'black': 7}, {'black': 250}]


def solve(black=100):
    return 2 * black + 6


def check(black=100):
    return sum(1 for x in range(black + 2) for y in range(3) if not (y == 1 and 1 <= x <= black))
