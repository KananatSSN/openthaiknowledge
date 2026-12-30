"""ข้อ 18 — 8x + 13y = 130, so 13 divides x: x = 13, y = 2 and x + y = 15.

``check`` tries all numbers; c is the 30 of the third angle."""
PARAMS = {'c': 30}
ANSWER = 15
VARIANTS = [{'c': 55}]


def solve(c=30):
    s = 160 - c                                             # 8x + 13y
    found = [(s - 13 * y) // 8 + y for y in range(1, s // 13 + 1) if (s - 13 * y) % 8 == 0 and s > 13 * y]
    return found[0] if len(found) == 1 else tuple(found)


def check(c=30):
    found = [x + y for x in range(1, 60) for y in range(1, 60) if (5 * x + 3 * y) + (3 * x + 20) + (10 * y + c) == 180]
    return found[0] if len(found) == 1 else tuple(sorted(found))

