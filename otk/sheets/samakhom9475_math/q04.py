"""ข้อ 4 — L is 522, 526, 462 and 435⅓ at the four corners: least where x + y = 10 meets 5x − y = 45.

``check`` finds the feasible corners itself; q is the coefficient of y."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'q': 6}
ANSWER = 'x + y = 10 และ 5x − y = 45'
VARIANTS = [{'q': 1}]


def solve(q=6):
    corners = {'y = 15 และ y − x = 5': (10, 15), 'y = 15 และ 5x − y = 45': (12, 15),
               'x + y = 10 และ y − x = 5': (Fraction(5, 2), Fraction(15, 2)),
               'x + y = 10 และ 5x − y = 45': (Fraction(55, 6), Fraction(5, 6))}
    return min(corners, key=lambda k: 2 * corners[k][0] + q * corners[k][1])


def check(q=6):
    rows = [('y = 15', 0, 1, 15), ('x + y = 10', -1, -1, -10), ('y − x = 5', -1, 1, 5), ('5x − y = 45', 5, -1, 45)]   # ≤
    best = []
    for (n1, a, b, c), (n2, d, e, f) in combinations(rows, 2):
        det = a * e - b * d
        x, y = Fraction(c * e - b * f, det), Fraction(a * f - c * d, det)
        if all(u * x + v * y <= w for _, u, v, w in rows):
            best.append((2 * x + q * y + 412, f'{n1} และ {n2}'))
    return min(best)[1]
