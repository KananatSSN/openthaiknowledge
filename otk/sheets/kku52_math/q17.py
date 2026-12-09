"""ข้อ 17 — figure n has n − 1 top rows of 2n circles, n middle rows of 2n + 1 circles with n + 1 black in each, and 2 bottom rows of
n + 2. Figure 7 has 7 × 8 = 56 black circles.

The answer is the black count. ``solve`` uses n(n + 1); ``check`` builds the figure row by row.
"""

PARAMS = {"n": 7}
ANSWER = 56
VARIANTS = [{"n": 1}, {"n": 3}, {"n": 10}]


def _figure(n):
    rows = [["w"] * (2 * n) for _ in range(n - 1)]
    rows += [["b"] * (n + 1) + ["w"] * n for _ in range(n)]
    rows += [["w"] * (n + 2) for _ in range(2)]
    return rows


def solve(n=7):
    return n * (n + 1)


def check(n=7):
    return sum(row.count("b") for row in _figure(n))
