"""ข้อ 26 — 11 km to the right and 12 km down, and the same back.

``check`` drives with a chosen way from D to E; f is the way FG."""
PARAMS = {'f': 8}
ANSWER = 46
VARIANTS = [{'f': 9}]


def solve(f=8):
    return 2 * (5 + 6) + 2 * (4 + f)


def check(f=8):
    found = set()
    for cd in range(6, 11):
        for de in range(1, 4):
            x, y = 5 - cd + 6, -4 + de - f       # the point G, seen from A
            assert x > 0 > y
            found.add(5 + 4 + cd + de + 6 + f + x - y)
    return found.pop() if len(found) == 1 else None

