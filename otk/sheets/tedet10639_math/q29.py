"""ข้อ 29 — Figure n has 3n² − 3n + 1 hexagons and 9n² − 3n sides.

``check`` draws the hexagons and collects the sides; n is the figure number 5."""
PARAMS = {'n': 5}
ANSWER = 210
VARIANTS = [{'n': 4}]


def solve(n=5):
    cells = 3 * n * n - 3 * n + 1
    rim = 6 * (2 * n - 1)
    return (6 * cells + rim) // 2


def check(n=5):
    steps = ((1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1))
    cells = [(a, b) for a in range(-n + 1, n) for b in range(-n + 1, n) if abs(a + b) < n]
    sides = {frozenset(((a, b), (a + x, b + y))) for a, b in cells for x, y in steps}
    return len(sides)

