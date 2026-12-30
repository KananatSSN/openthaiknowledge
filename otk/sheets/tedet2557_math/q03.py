"""ข้อ 3 — 1,728 = 12³.

``check`` counts layer by layer; c is the number of cubes."""
PARAMS = {'c': 1728}
ANSWER = 12
VARIANTS = [{'c': 1000}]


def solve(c=1728):
    return round(c ** (1 / 3))


def check(c=1728):
    n = total = 0
    while total < c:
        n += 1
        total += 3 * n * n - 3 * n + 1            # the new shell
    return n if total == c else None

