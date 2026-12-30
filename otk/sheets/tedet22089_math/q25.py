"""ข้อ 25 — 2 · 195 edges in the two layers and 141 upright ones.

``check`` builds the hexagons; n is the figure."""
PARAMS = {'n': 10}
ANSWER = 531
VARIANTS = [{'n': 9}]


def solve(n=10):
    flat = 3 * n * (n + 3) // 2
    return 2 * flat + n * n + 4 * n + 1


def check(n=10):
    points, sides = set(), set()
    for r in range(n):
        for c in range(r + 1):
            x, y = 2 * c - r, 3 * r
            ring = [(x, y - 2), (x + 1, y - 1), (x + 1, y + 1), (x, y + 2), (x - 1, y + 1), (x - 1, y - 1)]
            points |= set(ring)
            sides |= {frozenset((ring[k - 1], ring[k])) for k in range(6)}
    return 2 * len(sides) + len(points)

