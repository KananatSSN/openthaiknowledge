"""ข้อ 1 — The centre, two small circles and four quarter arcs.

``check`` compares the centres one with another; c lists the centres."""
PARAMS = {'c': [(0, 0), (0, 5), (0, -5), (0, 7), (7, 0), (-7, 0), (0, -7)]}
ANSWER = 7
VARIANTS = [{'c': [(0, 0), (0, 5), (0, -5), (7, 7), (7, 7)]}]


def solve(c=[(0, 0), (0, 5), (0, -5), (0, 7), (7, 0), (-7, 0), (0, -7)]):
    return len(set(map(tuple, c)))


def check(c=[(0, 0), (0, 5), (0, -5), (0, 7), (7, 0), (-7, 0), (0, -7)]):
    return sum(all(list(c[i]) != list(c[j]) for j in range(i)) for i in range(len(c)))

