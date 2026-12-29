"""ข้อ 19 — at the corners (0, 4), (1, 2) and (2, 1), 3x + 2y is 8, 7 and 8, so the least is at (1, 2).

The slope −3/2 means z is a multiple of 3x + 2y. ``p`` and ``q`` stand for a and b. ``check`` scans a grid of the region."""
from itertools import combinations

PARAMS = {'p': 3, 'q': 2}
ANSWER = -1
VARIANTS = [{'p': 1, 'q': 2}, {'p': 5, 'q': 2}]
LINES = ((-1, 2, 0), (1, 1, 3), (2, 1, 4), (1, 0, 0), (0, 1, 0))      # ax + by ≥ c


def solve(p=3, q=2):
    corners = []
    for (a, b, c), (d, e, f) in combinations(LINES, 2):
        det = a * e - b * d
        if det:
            x, y = (c * e - b * f) / det, (a * f - c * d) / det
            if all(m * x + n * y >= k - 1e-9 for m, n, k in LINES):
                corners.append((x, y))
    x, y = min(corners, key=lambda v: p * v[0] + q * v[1])
    return x - y


def check(p=3, q=2):
    best = min((p * x + q * y, x - y) for x in range(61) for y in range(61)
               if x <= 2 * y and x + y >= 30 and 2 * x + y >= 40)
    return best[1] / 10
