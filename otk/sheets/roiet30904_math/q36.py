"""ข้อ 36 — figure n has 1 + 2 + … + n grey triangles: figure 15 has 120.

The answer is the count. ``check`` builds the rows of upright triangles."""

PARAMS = {'n': 15}
ANSWER = 120
VARIANTS = [{'n': 1}, {'n': 4}, {'n': 30}]


def solve(n=15):
    return n * (n + 1) // 2


def check(n=15):
    return sum(len(range(row + 1)) for row in range(n))
