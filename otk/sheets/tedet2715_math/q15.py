"""ข้อ 15 — One round turns 270°, so it closes after four rounds of 9 m.

``check`` walks step after step; c is the third way."""
PARAMS = {'c': 2}
ANSWER = 36
VARIANTS = [{'c': 3}]


def solve(c=2):
    return 4 * (5 + 2 + c)


def check(c=2):
    place, face, way = 0, 1, 0
    while way == 0 or place != 0:
        for step in (5, 2, c):
            face *= 1j
            place += face * step
            way += step
    return way

