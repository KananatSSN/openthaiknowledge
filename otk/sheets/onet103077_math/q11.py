"""ข้อ 11 — One square and four triangles make a pyramid. The answer is the option number.

``check`` counts the faces of the prisms; nets are the options as numbers of (triangles, rectangles, pentagons)."""
PARAMS = {'nets': ((4, 1, 0), (2, 3, 0), (0, 5, 2), (0, 6, 0))}
ANSWER = 1
VARIANTS = [{'nets': ((0, 6, 0), (2, 3, 0), (4, 1, 0), (0, 5, 2))}]


def solve(nets=((4, 1, 0), (2, 3, 0), (0, 5, 2), (0, 6, 0))):
    return next(k for k, n in enumerate(nets, 1) if n[0] == 4)


def check(nets=((4, 1, 0), (2, 3, 0), (0, 5, 2), (0, 6, 0))):
    prism = {n: (2 * (n == 3), n + 2 * (n == 4), 2 * (n == 5)) for n in (3, 4, 5)}
    return next(k for k, n in enumerate(nets, 1) if n not in prism.values())

