"""ข้อ 7 — Turning half round G takes A to D and B to E.

``check`` uses coordinates; c is the length AB."""
PARAMS = {'c': 18}
ANSWER = 18
VARIANTS = [{'c': 21}]


def solve(c=18):
    return c


def check(c=18):
    # A = (0, 0), B = (c, 0), G = (30, 11)
    a, b, g = 0, c, 30
    d, e = 2 * g - a, 2 * g - b
    return abs(d - e)

