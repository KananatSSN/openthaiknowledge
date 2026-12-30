"""ข้อ 25 — 4 cards with 5 and 7 cards with 10.

``check`` tries the number of cards; g is the gain."""
PARAMS = {'g': 300}
ANSWER = 28
VARIANTS = [{'g': 335}]


def solve(g=300):
    b = (g - 5 * 11) // 35
    return b * (11 - b)


def check(g=300):
    return next(a * (11 - a) for a in range(12) if (10 * a + 50 * (11 - a)) - (5 * a + 10 * (11 - a)) == g)

