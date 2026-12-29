"""ข้อ 5 — the corners are (0, 0), (4, 0), (3, 3), (0, 5) and P is greatest at (4, 0): 140.

``check`` scans a grid of the region."""
from itertools import combinations

PARAMS = {'p': 35, 'q': -25}
ANSWER = 140
VARIANTS = [{'q': 25}, {'p': 10, 'q': 30}]
LINES = ((2, 3, 15), (3, 1, 12), (-1, 0, 0), (0, -1, 0))        # ax + by ≤ c


def solve(p=35, q=-25):
    best = []
    for (a, b, c), (d, e, f) in combinations(LINES, 2):
        k = a * e - b * d
        if k:
            x, y = (c * e - b * f) / k, (a * f - c * d) / k
            if all(m * x + n * y <= r + 1e-9 for m, n, r in LINES):
                best.append(p * x + q * y)
    return max(best)


def check(p=35, q=-25):
    return max(p * x + q * y for x in range(0, 41) for y in range(0, 51)
               if 2 * x + 3 * y <= 150 and 3 * x + y <= 120) / 10
