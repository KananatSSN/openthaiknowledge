"""ข้อ 29 — the corners are (0, 4), (3, 3) and (3/2, 5/2). As a < b ≤ 2a, P is greatest at (3, 3) and least at (3/2, 5/2):
3a + 3b = 15 and 1.5a + 2.5b = 10.5, so a = 2, b = 3 and a² + b² = 13.

``check`` finds the corners from pairs of lines and tries a, b in quarters."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'most': 15, 'least': Fraction(21, 2)}
ANSWER = 13
VARIANTS = [{'most': 21, 'least': Fraction(29, 2)}, {'most': 18, 'least': 13}, {'most': Fraction(15, 2), 'least': Fraction(21, 4)}]


def solve(most, least):
    s = Fraction(most) / 3
    b = least - Fraction(3, 2) * s
    a = s - b
    return a * a + b * b if 0 < a < b <= 2 * a else None


def check(most, least):
    rows = ((1, 3, 12), (-1, -1, -4), (1, -3, -6), (-1, 0, 0), (0, -1, 0))
    corners = set()
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        den = a * e - b * d
        if den:
            x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
            if all(p * x + q * y <= r for p, q, r in rows):
                corners.add((x, y))
    found = set()
    for i in range(1, 41):
        for j in range(i + 1, 2 * i + 1):
            a, b = Fraction(i, 4), Fraction(j, 4)
            P = [a * x + b * y for x, y in corners]
            if max(P) == most and min(P) == least:
                found.add(a * a + b * b)
    return found.pop() if len(found) == 1 else None
