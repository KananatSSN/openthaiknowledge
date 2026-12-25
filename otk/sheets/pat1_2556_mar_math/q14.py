"""ข้อ 14 — the corners are (0, 11), (4, 9), (12, 3), (14, 0). P there is 11a + 66, 13a + 54, 15a + 18, 14a. The greatest is 288 when
a = 18 (15·18 + 18 = 288, the others are smaller).

``top`` is the 288. The answer is the largest positive whole a. ``check`` scans the whole points for each a."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'top': 288}
ANSWER = 18
VARIANTS = [{'top': 318}, {'top': 184}, {'top': 99}]
ROWS = ((3, 4, 48), (1, 2, 22), (3, 2, 42), (-1, 0, 0), (0, -1, 0))


def solve(top):
    corners = set()
    for (a, b, c), (d, e, f) in combinations(ROWS, 2):
        den = a * e - b * d
        if den:
            x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
            if all(p * x + q * y <= r for p, q, r in ROWS):
                corners.add((x, y))
    # P = top at a corner fixes a; the corner must then be the best one
    fits = [(top - 6 * y) / (x + y) for x, y in corners if x + y]
    good = [a for a in fits if a > 0 and a == int(a) and max(a * (x + y) + 6 * y for x, y in corners) == top]
    return max(good)


def check(top):
    points = [(x, y) for x in range(15) for y in range(12) if all(p * x + q * y <= r for p, q, r in ROWS)]
    return max(a for a in range(1, 60) if max(a * (x + y) + 6 * y for x, y in points) == top)
