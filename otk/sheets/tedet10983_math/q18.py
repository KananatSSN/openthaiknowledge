"""ข้อ 18 — 11 boys in room 1.

``check`` tries the numbers; g is the number of girls of room 1."""
PARAMS = {'g': 9}
ANSWER = 15
VARIANTS = [{'g': 7}]


def solve(g=9):
    return 11 + 14 + 10 + 12 - g - 13 - 10


def check(g=9):
    found = [x for b in range(20) for x in range(40) if 10 < b < 12 and b + 14 + 10 + 12 == g + x + 13 + 10]
    assert len(found) == 1
    return found[0]

