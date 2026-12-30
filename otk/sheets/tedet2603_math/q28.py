"""ข้อ 28 — One large camera covers 17.3 m of the corridor at one end, and two small ones side by side cover the rest: 3 + 2 = 5.

``check`` shows by the edge of the corridor that nothing cheaper works and tests the layout on a grid; p is the price of the large camera."""
from math import hypot, sqrt

PARAMS = {'p': 3}
ANSWER = 5
VARIANTS = [{'p': 2}]


def solve(p=3):
    return min(p + 2, 2 * p)


def check(p=3):
    # a small circle covers at most sqrt(200) m of the edge, a large one at most 4 * sqrt(75) + 10 m; the edge has 60 m
    best = min(p * m + n for m in range(5) for n in range(8) if m * (4 * sqrt(75) + 10) + n * sqrt(200) >= 60)
    spots = ((8.6, 5, 10), (18.6, 2.5, 5), (18.6, 7.5, 5))
    full = all(any(hypot(x / 10 - a, y / 10 - b) <= r for a, b, r in spots) for x in range(201) for y in range(101))
    return best if full and best == p + 2 else None

