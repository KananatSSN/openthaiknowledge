"""ข้อ 19 — the corner (750, 1,875) gives the most money, 27,750.

``check`` goes through every whole number of the first kind."""
PARAMS = {'p': (12, 10)}
ANSWER = 2625
VARIANTS = [{'p': (10, 15)}, {'p': (16, 10)}]


def solve(p=(12, 10)):
    corners = ((0, 0), (0, 2500), (750, 1875), (2000, 0))
    return sum(max(corners, key=lambda c: p[0] * c[0] + p[1] * c[1]))


def check(p=(12, 10)):
    best = max((p[0] * x + p[1] * y, x, y) for x in range(2001) for y in (min((15000 - 5 * x) // 6, (6000 - 3 * x) // 2),))
    return best[1] + best[2]
