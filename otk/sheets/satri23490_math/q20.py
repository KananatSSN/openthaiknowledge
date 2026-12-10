"""ข้อ 20 — figure n has three columns of n cubes and one of n − 1: 4n − 1 cubes, so figure 17 has 67 cubes of 8 cm³: 536.

The answer is the volume. ``check`` builds the columns."""

PARAMS = {'n': 17, 'vol': 8}
ANSWER = 536
VARIANTS = [{'n': 10}, {'vol': 27}, {'n': 5, 'vol': 1}]


def solve(n=17, vol=8):
    return (4 * n - 1) * vol


def check(n=17, vol=8):
    return len({(x, y, z) for x in range(2) for y in range(2) for z in range(n - (x == 1 and y == 0))}) * vol
