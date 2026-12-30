"""ข้อ 23 — The dotted way is 12 cm, the way past the shop 16 cm.

``check`` finds the places with coordinates; m is the length of the dotted way."""
PARAMS = {'m': 480}
ANSWER = 640
VARIANTS = [{'m': 600}]


def solve(m=480):
    first = 4 + 3 - 3 - 2                    # across
    down = 5 - 2 - 2                          # the first part of the dotted way is 1 more than this street
    return m * (first + 2 + 3 + 5 + 2 + 2) // (4 + 2 + 3 + 3) if down == 1 else None


def check(m=480):
    home, shop = (0, 0), (5, 2)
    school = (4 + 3, 2 - 5 - 2)
    way = lambda p, r: abs(p[0] - r[0]) + abs(p[1] - r[1])
    return m * (way(home, shop) + way(shop, school)) // way(home, school)

