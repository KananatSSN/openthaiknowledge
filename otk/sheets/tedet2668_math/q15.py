"""ข้อ 15 — 05:57 to 18:34.

``check`` counts the minutes; t lists sunrise and sunset."""
PARAMS = {'t': ((5, 57), (18, 34))}
ANSWER = 757
VARIANTS = [{'t': ((6, 1), (18, 32))}]


def solve(t=((5, 57), (18, 34))):
    (a, b), (c, d) = t
    return (c - a) * 60 + d - b


def check(t=((5, 57), (18, 34))):
    (h, m), end = t
    n = 0
    while (h, m) != end:
        m += 1
        n += 1
        if m == 60:
            h, m = h + 1, 0
    return n

