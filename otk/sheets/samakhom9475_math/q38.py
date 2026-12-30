"""ข้อ 38 — y = 25 + 75(x/700)², so y(900) = 25 + 75 · 81/49 = 7300/49 feet.

``check`` puts a parabola with vertex V through P and its mirror image by interpolation; q is BC."""
from fractions import Fraction

PARAMS = {'q': 900}
ANSWER = 7300 / 49
VARIANTS = [{'q': 1400}]


def solve(q=900):
    return 25 + 75 * (q / 700) ** 2


def check(q=900):
    pts = [(-700, 100), (0, 25), (700, 100)]
    total = Fraction(0)
    for i, (xi, yi) in enumerate(pts):
        term = Fraction(yi)
        for j, (xj, _) in enumerate(pts):
            if j != i:
                term *= Fraction(q - xj, xi - xj)
        total += term
    return float(total)
