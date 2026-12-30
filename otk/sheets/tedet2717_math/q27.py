"""ข้อ 27 — 16 corners and 19 sides: 16 + 19 · 9 = 187.

``check`` builds the four hexagons and lays the marbles; t is the number of marbles."""
PARAMS = {'t': 187}
ANSWER = 11
VARIANTS = [{'t': 149}]


def solve(t=187):
    return (t - 16) // 19 + 2


def check(t=187):
    ring = ((2, 0), (1, 1), (-1, 1), (-2, 0), (-1, -1), (1, -1))
    sides = set()
    for x, y in ((0, 1), (0, -1), (3, 0), (-3, 0)):
        p = [(x + a, y + b) for a, b in ring]
        sides |= {frozenset((p[i], p[i - 1])) for i in range(6)}
    corners = set().union(*sides)
    m = 2
    while len(corners) + len(sides) * (m - 2) < t:
        m += 1
    return m if len(corners) + len(sides) * (m - 2) == t else None

