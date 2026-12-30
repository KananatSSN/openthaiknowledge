"""ข้อ 9 — The reflection swaps the coordinates. The answer is the option number.

``check`` tests that y = x is the perpendicular bisector; o lists the points of the options."""
PARAMS = {'o': ((-1, -5), (3, -2), (-1, -1), (2, -1), (2, -3))}
ANSWER = 4
VARIANTS = [{'o': ((-1, -5), (-2, -3), (-1, -1), (-2, 1), (2, -3))}]


def solve(o=((-1, -5), (3, -2), (-1, -1), (2, -1), (2, -3))):
    p = ((-5, 1), (-3, -2), (-1, 1), (-1, 2), (-2, 3))
    return next(k for k in range(5) if o[k] == p[k][::-1]) + 1


def check(o=((-1, -5), (3, -2), (-1, -1), (2, -1), (2, -3))):
    p = ((-5, 1), (-3, -2), (-1, 1), (-1, 2), (-2, 3))
    ok = [k for k, ((a, b), (c, d)) in enumerate(zip(p, o), 1) if a + c == b + d and (c - a) + (d - b) == 0]
    return ok[0] if len(ok) == 1 else None

