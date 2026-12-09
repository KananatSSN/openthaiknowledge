"""ข้อ 16 — 6 teams, a round robin of 15 matches, 3 points a win and 1 each for a draw: a decided match gives 3 points and a draw 2, so
45 − D = 4 + 5 + 6 + 7 + 8 + 9 = 39 and D = 6.

The answer is the number of draws. ``check`` tries every D with 2D + 3(15 − D) equal to the total.
"""

PARAMS = {"points": (4, 5, 6, 7, 8, 9)}
ANSWER = 6
VARIANTS = [{"points": (3, 4, 5, 6, 7, 10)}, {"points": (0, 3, 6, 9, 12, 15)}, {"points": (5, 5, 5, 5, 5, 5)}]


def solve(points=(4, 5, 6, 7, 8, 9)):
    n = len(points)
    return 3 * n * (n - 1) // 2 - sum(points)


def check(points=(4, 5, 6, 7, 8, 9)):
    m = len(points) * (len(points) - 1) // 2
    hits = [d for d in range(m + 1) if 2 * d + 3 * (m - d) == sum(points)]
    return hits[0] if hits else None
