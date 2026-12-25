"""ข้อ 17 — with the centre at the origin the foci are (0, ±1) and E is x² + y²/2 = 1, which holds (1/3, 4/3): the key.

The stem does not fix E: foci (0.6, ±0.8) also give an ellipse that touches C at (1, 0), and it holds (1/3, 2/3). ``F`` is one focus; the other is
its mirror image in the x-axis. The answer lists the points on E. ``check`` adds the distances to the foci."""
import math
from fractions import Fraction

PARAMS = {'F': (0, 1)}
ANSWER = (4,)
VARIANTS = [{'F': (Fraction(3, 5), Fraction(4, 5))}, {'F': (Fraction(4, 5), Fraction(3, 5))}, {'F': (Fraction(-3, 5), Fraction(4, 5))}]
H, T = Fraction(1, 2), Fraction(1, 3)
POINTS = ((H, 3 * H), (H, 5 * H), (T, 2 * T), (T, 4 * T))


def solve(F):
    b2 = (1 - F[0]) ** 2                                  # (1, 0) is the end of the short axis
    a2 = b2 + F[1] ** 2
    return tuple(i for i, (x, y) in enumerate(POINTS, 1) if (x - F[0]) ** 2 / Fraction(b2) + y * y / Fraction(a2) == 1)


def check(F):
    both = lambda P: math.dist(P, F) + math.dist(P, (F[0], -F[1]))
    return tuple(i for i, P in enumerate(POINTS, 1) if abs(both(P) - both((1, 0))) < 1e-9)
