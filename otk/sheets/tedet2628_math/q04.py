"""ข้อ 4 — 6 − 3.

``check`` compares all kinds; c lists the numbers of quadrilaterals, triangles and circles."""
PARAMS = {'c': (6, 3, 4)}
ANSWER = 3
VARIANTS = [{'c': (6, 2, 4)}]


def solve(c=(6, 3, 4)):
    return max(c) - min(c)


def check(c=(6, 3, 4)):
    return max(a - b for a in c for b in c)

