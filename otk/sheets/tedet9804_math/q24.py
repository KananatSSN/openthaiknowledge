"""ข้อ 24 — 28 hexagons have 168 sides, and 63 are used twice.

``check`` lays the hexagons; n is the figure 7."""
PARAMS = {'n': 7}
ANSWER = 105
VARIANTS = [{'n': 5}]


def solve(n=7):
    return 6 * (n * (n + 1) // 2) - 3 * (n * (n - 1) // 2)


def check(n=7):
    rods = set()
    for r in range(n):
        for c in range(r + 1):
            x, y = 2 * c - r, r                  # the neighbours are (±2, 0) and (±1, ±1)
            for a, b in ((2, 0), (-2, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)):
                rods.add((2 * x + a, 2 * y + b)) # the middle of the common side
    return len(rods)

