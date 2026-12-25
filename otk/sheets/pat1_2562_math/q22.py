"""ข้อ 22 — f(x) = 3 − (x − 1)², and its integral from −1 to 2 is 9 − 3 = 6.

``top`` is the vertex and ``via`` the other point. ``check`` puts the quadratic through the point, its mirror image and
the vertex (Lagrange) and integrates by Simpson's rule."""
from fractions import Fraction

PARAMS = {'top': (1, 3), 'via': (2, 2), 'lo': -1, 'hi': 2}
ANSWER = 6
VARIANTS = [{'top': (1, 5)}, {'lo': 0, 'hi': 4}, {'top': (-1, 4), 'via': (1, 2)}]


def solve(top, via, lo, hi):
    h, k = top
    a = Fraction(via[1] - k, (via[0] - h) ** 2)
    return k * (hi - lo) + a * ((hi - h) ** 3 - (lo - h) ** 3) / 3


def check(top, via, lo, hi):
    pts = [top, via, (2 * top[0] - via[0], via[1])]

    def f(x):
        total = Fraction(0)
        for i, (xi, yi) in enumerate(pts):
            term = Fraction(yi)
            for j, (xj, _) in enumerate(pts):
                if i != j:
                    term *= Fraction(x - xj) / (xi - xj)
            total += term
        return total
    return (hi - lo) * (f(lo) + 4 * f(Fraction(lo + hi, 2)) + f(hi)) / 6
