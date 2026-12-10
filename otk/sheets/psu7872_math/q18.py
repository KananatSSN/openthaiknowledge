"""ข้อ 18 — the piece is a 3 × 3 square with a right isosceles triangle (legs 3): area 13.5. Two pieces make a 3 × 9 rectangle and
three rectangles a 9 × 9 square. A square of side s needs s² = 13.5k with s built from edges 3, 3√2, 6; k = 2, 4 give 3√3 and 3√6,
not of that form, so 9 is least and the perimeter is 36.

The answer is the perimeter. ``u`` is the scale (3 in the paper). ``solve`` uses the area and edge argument; ``check`` searches for
tilings of 1 × 1, 2 × 2, 3 × 3 boards (in units of u) cut into quarter triangles."""

from fractions import Fraction

PARAMS = {'u': 3}
ANSWER = 36
VARIANTS = [{'u': 1}, {'u': 2}, {'u': 5}]


def solve(u=3):
    import math
    area = Fraction(3, 2)                           # in units of u²
    for k in range(1, 100):
        s2 = area * k
        # s = a + b√2 with a, b ≥ 0 whole: s² = a² + 2b² + 2ab√2 must be rational, so a = 0 or b = 0
        for a in range(0, 20):
            if a * a == s2:
                return 4 * a * u
        for b in range(1, 20):
            if 2 * b * b == s2:
                return 4 * b * u * math.sqrt(2)
    return None


def check(u=3):
    base = {(3, 5), (5, 3), (3, 1), (1, 3), (7, 3), (9, 1)}     # quarter centroids ×6: a square cell plus half the next
    shapes = set()
    for refl in (False, True):
        pts = {(-x, y) if refl else (x, y) for x, y in base}
        for _ in range(4):
            pts = {(-y, x) for x, y in pts}
            mx = min(x for x, _ in pts) // 6 * 6
            my = min(y for _, y in pts) // 6 * 6
            shapes.add(frozenset((x - mx, y - my) for x, y in pts))
    for n in range(1, 4):
        board = {(6 * i + 3 + dx, 6 * j + 3 + dy) for i in range(n) for j in range(n) for dx, dy in ((0, 2), (2, 0), (0, -2), (-2, 0))}
        if len(board) % 6:
            continue
        places = [frozenset((x + 6 * i, y + 6 * j) for x, y in s) for s in shapes for i in range(-1, n + 1) for j in range(-1, n + 1)]
        places = [p for p in places if p <= board]

        def cover(left):
            if not left:
                return True
            first = min(left)
            return any(cover(left - p) for p in places if first in p and p <= left)

        if cover(frozenset(board)):
            return 4 * n * u
    return None
