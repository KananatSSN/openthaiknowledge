"""ข้อ 18 — 36 goats and 39 chickens.

``check`` tries the numbers; g is the 144 legs."""
PARAMS = {'g': 144}
ANSWER = 75
VARIANTS = [{'g': 168}]


def solve(g=144):
    return g // 4 + 78 // 2


def check(g=144):
    goats = next(n for n in range(500) if 4 * n == g)
    chickens = next(n for n in range(500) if n + n == 78)
    return goats + chickens

