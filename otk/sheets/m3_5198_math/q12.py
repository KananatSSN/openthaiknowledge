"""ข้อ 12 — 2w + p = 40 and 3w + 4p = 100 give w = 12 and p = 16 (option 1).

The answer is (watermelon, pomelo). ``check`` tries prices."""

from fractions import Fraction

PARAMS = {'eqs': ((2, 1, 40), (3, 4, 100))}
ANSWER = (12, 16)
VARIANTS = [{'eqs': ((2, 1, 50), (3, 4, 125))}, {'eqs': ((1, 1, 30), (3, 4, 100))}, {'eqs': ((2, 3, 60), (3, 4, 85))}]


def solve(eqs=((2, 1, 40), (3, 4, 100))):
    (a, b, c), (d, e, f) = (tuple(Fraction(str(t)) for t in eq) for eq in eqs)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(eqs=((2, 1, 40), (3, 4, 100))):
    for x in range(0, 1001):
        for y in range(0, 1001):
            if all(a * x + b * y == c for a, b, c in eqs):
                return (x, y)
    return None
