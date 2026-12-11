"""ข้อ 16 — sides a ≤ b < c make an obtuse triangle when a + b > c and c² > a² + b²: {2, 3, 4} (16 > 13); {1, 2, 3} is not a
triangle and the others are acute or right.

The answer is the option set. ``solve`` compares squares; ``check`` finds the largest angle by the law
of cosines."""

import math

PARAMS = {'options': ((1, 2, 3), (2, 3, 4), (3, 4, 5), (4, 5, 6), (5, 6, 7))}
ANSWER = (2, 3, 4)
VARIANTS = [{'options': ((2, 2, 3), (3, 3, 4), (6, 8, 10))}, {'options': ((4, 6, 9), (5, 5, 7), (2, 5, 8))},
            {'options': ((3, 5, 7), (7, 8, 9), (1, 1, 2))}]


def solve(options=PARAMS['options']):
    hits = [t for t in options if (s := sorted(t))[0] + s[1] > s[2] and s[2] ** 2 > s[0] ** 2 + s[1] ** 2]
    return hits[0] if len(hits) == 1 else None


def check(options=PARAMS['options']):
    hits = []
    for t in options:
        a, b, c = sorted(t)
        if a + b <= c:
            continue
        if math.degrees(math.acos((a * a + b * b - c * c) / (2 * a * b))) > 90 + 1e-9:
            hits.append(t)
    return hits[0] if len(hits) == 1 else None
