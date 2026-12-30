"""ข้อ 17 — 18 vegetables on 9 spaces, so 2 for each.

``check`` tries the scale; a lists Ali's bars."""
PARAMS = {'a': (7, 5, 6)}
ANSWER = 12
VARIANTS = [{'a': (7, 5, 15)}]


def solve(a=(7, 5, 6)):
    return sum(a) // (2 + 1 + 6) * 6


def check(a=(7, 5, 6)):
    return next(6 * v for v in range(1, 50) if 2 * v + v + 6 * v == sum(a))

