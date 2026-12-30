"""ข้อ 6 — 7 level sticks and 12 slanted ones.

``check`` collects the sides of all small triangles; n is the 5 triangles in a row."""
PARAMS = {'n': 5}
ANSWER = 19
VARIANTS = [{'n': 7}]


def solve(n=5):
    k = (n + 1) // 2                             # sticks in the middle line
    return k + 2 * (k - 1) + 2 * (n + 1)


def check(n=5):
    sides = set()
    for y in (1, -1):                            # the upper and the lower row
        for i in range(n):
            if i % 2 == 0:
                t = ((i, 0), (i + 2, 0), (i + 1, y))
            else:
                t = ((i, y), (i + 2, y), (i + 1, 0))
            sides |= {frozenset((t[k - 1], t[k])) for k in range(3)}
    return len(sides)

