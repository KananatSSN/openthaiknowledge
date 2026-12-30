"""ข้อ 11 — 4 · 3 pairs of lines without the two corners on the slanted line.

``check`` tests all pairs of lines; c is the number of columns."""
PARAMS = {'c': 3}
ANSWER = 10
VARIANTS = [{'c': 5}]


def solve(c=3):
    return (c + 1) * 3 - 2 - (c % 2 == 0)


def check(c=3):
    # the slanted line meets the upright x at height 2x/c
    return sum(2 * x != y * c for x in range(c + 1) for y in range(3))

