"""ข้อ 13 — The two triangles must close the opposite ends of the three rectangles. The answer is the option number.

``check`` compares the ends; nets gives the number of triangles above and below in each option."""
PARAMS = {'nets': ((1, 1), (2, 0), (2, 0), (2, 1))}
ANSWER = 1
VARIANTS = [{'nets': ((2, 1), (2, 0), (1, 1), (0, 2))}]


def solve(nets=((1, 1), (2, 0), (2, 0), (2, 1))):
    return nets.index((1, 1)) + 1


def check(nets=((1, 1), (2, 0), (2, 0), (2, 1))):
    # a triangular prism has 6 corners at the ends: three above and three below
    return next(k for k, (up, down) in enumerate(nets, 1) if up + down + 3 == 5 and up == down)

