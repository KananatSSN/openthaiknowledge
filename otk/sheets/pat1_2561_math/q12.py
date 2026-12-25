"""ข้อ 12 — P is constant along the edge x + 2y = 12, so ax + by is a multiple of x + 2y and b = 2a.

``edge`` is that line and ``others`` the remaining constraints px + qy ≤ r (with x, y ≥ 0). The answer is b/a.
``check`` lists the corners and tries ratios until two corners of the edge tie for the greatest P."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'edge': (1, 2, 12), 'others': ((-1, -1, -6), (-1, 2, 0))}
ANSWER = 2
VARIANTS = [{'edge': (1, 3, 12), 'others': ((-1, -1, -6), (-1, 3, 0))}, {'edge': (2, 3, 18), 'others': ((-1, 1, 0),)},
            {'edge': (1, 4, 16), 'others': ((-1, 2, 1),)}]


def solve(edge, others):
    return Fraction(edge[1], edge[0])


def check(edge, others):
    rows = [edge, *others, (-1, 0, 0), (0, -1, 0)]
    corners = set()
    for (a, b, c), (d, e, f) in combinations(rows, 2):
        den = a * e - b * d
        if den:
            x, y = Fraction(c * e - b * f, den), Fraction(a * f - c * d, den)
            if all(p * x + q * y <= r for p, q, r in rows):
                corners.add((x, y))
    on_edge = [p for p in corners if edge[0] * p[0] + edge[1] * p[1] == edge[2]]
    assert len(on_edge) == 2
    good = []
    for ratio in sorted({Fraction(n, d) for d in range(1, 5) for n in range(1, 25)}):
        best = max(x + ratio * y for x, y in corners)
        if all(x + ratio * y == best for x, y in on_edge):
            good.append(ratio)
    return good[0] if len(good) == 1 else None
