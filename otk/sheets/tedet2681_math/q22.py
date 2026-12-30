"""ข้อ 22 — 8X + 20 = 772 gives 94, and 8 · 7 + 38 = 94.

``check`` tries the numbers; r is the 772."""
PARAMS = {'r': 772}
ANSWER = 7
VARIANTS = [{'r': 708}]


def solve(r=772):
    inner = (r + 7 - 3 * 9) // 8
    return (inner + 7 - 5 * 9) // 8


def check(r=772):
    club = lambda a, b: a * 8 + b * 9 - 7
    return next(x for x in range(100) if club(club(x, 5), 3) == r)

