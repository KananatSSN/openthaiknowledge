"""ข้อ 38 — the corners give the largest value 21 at (18, 1) and the smallest 7.5 at (3, 2.5): 157.5.

``w`` are the weights of x and y and ``c`` the 2. ``solve`` uses the corners; ``check`` a grid of halves that holds them."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'w': (1, 1), 'c': 2}
ANSWER = Fraction(315, 2)
VARIANTS = [{'c': 0}, {'w': (2, 1)}, {'w': (1, 3), 'c': -1}]
# px + qy ≥ r
RULES = ((1, 2, 8), (5, 2, 20), (-1, -4, -22), (1, 0, 1), (0, 1, 1), (0, -1, -8))


def solve(w, c):
    values = []
    for (a, b, r), (d, e, s) in combinations(RULES, 2):
        n = a * e - b * d
        if n:
            x, y = Fraction(r * e - b * s, n), Fraction(a * s - r * d, n)
            if all(p * x + q * y >= t for p, q, t in RULES):
                values.append(w[0] * x + w[1] * y + c)
    return max(values) * min(values)


def check(w, c):
    values = [w[0] * x + w[1] * y + c for i in range(2, 61) for j in range(2, 17) for x, y in ((Fraction(i, 2), Fraction(j, 2)),)
              if x + 2 * y >= 8 and 5 * x + 2 * y >= 20 and x + 4 * y <= 22]
    return max(values) * min(values)
