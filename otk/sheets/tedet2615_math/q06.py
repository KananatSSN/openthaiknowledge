"""ข้อ 6 — 4 circles, 6 triangles and 3 quadrilaterals. The answer is the option number.

``check`` builds the picture from each supply; o lists circles, triangles and quadrilaterals."""
PARAMS = {'o': ((3, 6, 3), (4, 5, 7), (3, 5, 5), (4, 6, 3), (5, 6, 5))}
ANSWER = 4
VARIANTS = [{'o': ((3, 6, 3), (4, 6, 3), (3, 5, 5), (4, 5, 7), (5, 6, 5))}]


def solve(o=((3, 6, 3), (4, 5, 7), (3, 5, 5), (4, 6, 3), (5, 6, 5))):
    return o.index((3 + 1, 6, 5 - 2)) + 1


def check(o=((3, 6, 3), (4, 5, 7), (3, 5, 5), (4, 6, 3), (5, 6, 5))):
    return next(k for k, (c, t, s) in enumerate(o, 1) if c - 3 == 1 and t == 6 and s + 2 == 5)

