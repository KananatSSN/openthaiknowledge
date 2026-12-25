"""ข้อ 14 — a line parallel to the axis of a parabola, or to an asymptote of a hyperbola, meets it once without touching it: only the ellipse.

``conics`` holds (A, B, E, F) of Ax² + By² + Ey + F = 0 for the ellipse, parabola and hyperbola. The answer lists the curves for which the
sentence holds. ``check`` looks for such lines."""
PARAMS = {'conics': ((1, 2, 0, -4), (1, 0, -1, 0), (1, -1, 0, -1))}
ANSWER = (1,)
VARIANTS = [{'conics': ((4, -9, 0, 5), (1, 1, 0, -1), (3, 5, 1, -2))}, {'conics': ((2, 0, 3, 1), (-1, -4, 0, 9), (-4, 1, 2, 7))},
            {'conics': ((1, 1, 2, -5), (2, 3, 0, -1), (0, 1, 0, 0))}]


def solve(conics):
    return tuple(i for i, (a, b, _, _) in enumerate(conics, 1) if a * b > 0)


def check(conics):
    def crossed_once(a, b, e, f):
        # on (x + pt, y + qt) the equation is a quadratic in t; without its square it has one root and no tangency
        for p in range(-6, 7):
            for q in range(-6, 7):
                if (p, q) != (0, 0) and a * p * p + b * q * q == 0:
                    if any(2 * a * x * p + 2 * b * y * q + e * q for x in range(3) for y in range(3)):
                        return True
        return False
    # y² = 0 is a double line, crossed once by the lines that are not along it
    return tuple(i for i, c in enumerate(conics, 1) if not crossed_once(*c) and c[0] and c[1])
