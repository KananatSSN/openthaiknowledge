"""ข้อ 14 — The middle of 140 and 100.

``check`` walks along the line; y is the year."""
PARAMS = {'y': 2002}
ANSWER = 120
VARIANTS = [{'y': 2004}]


def solve(y=2002):
    v = {1997: 190, 1999: 220, 2001: 140, 2003: 100, 2005: 60}
    return (v[y - 1] + v[y + 1]) // 2


def check(y=2002):
    p = ((1997, 190), (1999, 220), (2001, 140), (2003, 100), (2005, 60))
    for (a, u), (b, w) in zip(p, p[1:]):
        if a <= y <= b:
            return u + (w - u) * (y - a) // (b - a)
    return None

