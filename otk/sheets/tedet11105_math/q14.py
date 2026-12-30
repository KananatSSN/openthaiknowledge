"""ข้อ 14 — 8 and 2 hits.

``check`` works out all scores; h lists the hits."""
PARAMS = {'h': (4, 7, 8, 2, 6)}
ANSWER = 42
VARIANTS = [{'h': (4, 7, 9, 2, 6)}]


def solve(h=(4, 7, 8, 2, 6)):
    return (max(h) - min(h)) * (5 + 2)


def check(h=(4, 7, 8, 2, 6)):
    points = [20 + 5 * k - 2 * (10 - k) for k in h]
    return max(points) - min(points)

