"""ข้อ 8 — figure n has three columns of n cubes and one of n − 1 (4n − 1 cubes); figure 20 has 79 cubes of 8 cm³: 632 cm³.

The answer is the volume. ``check`` stacks the columns."""

PARAMS = {'n': 20, 'v': 8}
ANSWER = 632
VARIANTS = [{'n': 1}, {'n': 5}, {'v': 27}]


def solve(n=20, v=8):
    return (4 * n - 1) * v


def check(n=20, v=8):
    return sum(h for h in (n, n, n, n - 1)) * v
