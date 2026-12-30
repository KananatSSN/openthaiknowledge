"""ข้อ 6 — Two large and four small triangles.

``check`` chooses one upright, one level line and the slanted line; n is the number of parts on each side."""
PARAMS = {'n': 2}
ANSWER = 6
VARIANTS = [{'n': 3}]


def solve(n=2):
    return n * (n + 1)


def check(n=2):
    # the diagonal meets every upright at the height of its number
    return sum(len({(x, x), (y, y), (x, y)}) == 3 for x in range(n + 1) for y in range(n + 1))

