"""ข้อ 18 — 2 · 40.

``check`` mirrors the directions with a number for the angle EAC; m is the angle between the lines."""
PARAMS = {'m': 40}
ANSWER = 80
VARIANTS = [{'m': 35}]


def solve(m=40):
    # two mirrors one after the other turn by twice the angle between them
    return 2 * m


def check(m=40):
    found = set()
    for c in range(m + 1, 2 * m):
        # directions from l: C at c, B at −c, D mirrored in m
        d = 2 * m - c
        found.add(d + c)
    assert len(found) == 1
    return found.pop()

