"""ข้อ 16 — x → (x + 1)/(x − 1) undoes itself, so there are two equations for g at the two places: g(x) = 2x/(x² + 1).

``xs`` are places where the answer gives g(x). ``check`` solves the two equations at each place."""
from fractions import Fraction

PARAMS = {'xs': (2, 3, Fraction(-1, 2))}
ANSWER = (Fraction(4, 5), Fraction(3, 5), Fraction(-4, 5))
VARIANTS = [{'xs': (0, -1)}, {'xs': (7,)}, {'xs': (Fraction(5, 3), -4)}]


def solve(xs):
    return tuple(Fraction(2 * x) / (x * x + 1) for x in xs)


def check(xs):
    out = []
    for x in xs:
        u = Fraction(x + 1) / (x - 1)
        # g(x) + x·g(u) = x and u·g(x) + g(u) = u
        det = 1 - x * u
        gx, gu = (x - x * u) / det, (u - u * x) / det
        assert gx + x * gu == x and u * gx + gu == u
        out.append(gx)
    return tuple(out)
