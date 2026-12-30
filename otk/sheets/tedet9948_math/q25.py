"""ข้อ 25 — The outline 2 + 7√2 and the two gaps 2 + √2 and 4.

``check`` adds the sides from the corners of the figure; s is the 2 of the side 2√2."""
from fractions import Fraction

PARAMS = {'s': 2}
ANSWER = 64
VARIANTS = [{'s': 4}]


def solve(s=2):
    return (8 * s // 2) * (8 * s // 2)


def check(s=2):
    # corners in units of a quarter of the side; whole steps give √2, slanted steps whole numbers
    loops = (((0, 0), (0, 4), (1, 5), (3, 5), (4, 4), (4, 0)), ((1, 1), (3, 1), (2, 2)), ((2, 2), (3, 3), (2, 4), (1, 3)))
    straight = slanted = 0
    for p in loops:
        for (a, b), (c, d) in zip(p, p[1:] + p[:1]):
            if a == c or b == d:
                straight += abs(a - c) + abs(b - d)
            else:
                slanted += abs(a - c)
    # a step is s√2/4 long straight and s/2 slanted
    return Fraction(slanted * s, 2) * Fraction(straight * s, 4)

