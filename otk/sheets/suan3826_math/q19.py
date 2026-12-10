"""ข้อ 19 — the rectangle (8 high, w wide) minus the union of the two half-discs is the two y regions: 8w − (16π − x) = 2y, and
x = 2y gives w = 2π = 6.28, so the perimeter is 2(8 + 6.28) = 28.56 cm.

The answer is the perimeter (π = 3.14). x is read as twice one y region, as the transcript does. ``check`` finds w by bisection on
numerically integrated areas and rescales π."""

from fractions import Fraction

PARAMS = {'r': 4, 'pi': (314, 100)}
ANSWER = 28.56
VARIANTS = [{'r': 3}, {'r': 5}, {'pi': (22, 7)}]
TOL = 1e-3
NOTE = "The end of the sentence is blurred; x = 2y is the transcript's reading and the only one that gives a printed choice."


def solve(r=4, pi=(314, 100)):
    p = Fraction(*pi)
    w = p * r / 2   # the rectangle 2r by w equals both half-discs: 2r·w = πr²
    return float(2 * (2 * r + w))


def check(r=4, pi=(314, 100)):
    import math
    def lens(w):
        # overlap of the half-discs centred at (0, 0) and (w, 0), radius r, integrated in horizontal strips
        n, tot = 4000, 0.0
        for i in range(n):
            yy = -r + (i + 0.5) * 2 * r / n
            h = math.sqrt(max(0.0, r * r - yy * yy))
            tot += max(0.0, h - (w - h)) * 2 * r / n
        return tot
    lo, hi = 0.0, 2.0 * r
    for _ in range(60):
        w = (lo + hi) / 2
        x = lens(w)
        y = (2 * r * w - (math.pi * r * r - x)) / 2
        if x > 2 * y:
            lo = w
        else:
            hi = w
    w = (lo + hi) / 2 * (pi[0] / pi[1]) / math.pi
    return 2 * (2 * r + w)
