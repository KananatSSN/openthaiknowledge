"""ข้อ 14 — A slanted cut is an ellipse or a piece of one, never a strip with round ends. The answer is the option number.

``check`` compares the shapes of all cuts; o is the order of the printed options."""
from math import sqrt

PARAMS = {'o': (0, 1, 2, 3, 4)}
ANSWER = 4
VARIANTS = [{'o': (0, 3, 2, 1, 4)}]


def solve(o=(0, 1, 2, 3, 4)):
    return o.index(3) + 1


def check(o=(0, 1, 2, 3, 4)):
    # a cut that leans by the angle t: at the height u in the plane the half width is √(1 − (u·cos t + c)²)
    seen = {0, 1}                                # upright cut and level cut
    for c in (0.0, 0.5):
        for lean in (0.5, 0.8, 0.95):
            half = [sqrt(max(0.0, 1 - (u / 50 * lean + c) ** 2)) for u in range(-200, 201)]
            wide = [w for w in half if w > 1e-9]
            if any(abs(a - b) < 1e-12 and abs(b - d) < 1e-12 for a, b, d in zip(wide, wide[1:], wide[2:])):
                seen.add(3)                      # a stretch with straight parallel sides
            else:
                seen |= {2, 4}
    return next(k for k, i in enumerate(o, 1) if i not in seen)

