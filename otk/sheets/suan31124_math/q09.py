"""ข้อ 9 — the four small circles (radius 5) overlap in four lenses of 12.5π − 25 each; the unshaded part is 100π − 8 lenses = 200 m², so
the job costs 4,000 baht.

The answer is the cost. The shading is read as the transcript describes it. ``check`` counts grid points with numpy."""

from fractions import Fraction

PARAMS = {'R': 10, 'rate': 20}
ANSWER = 4000
VARIANTS = [{'rate': 30}, {'R': 20}, {'R': 6, 'rate': 10}]
TOL = 20
NOTE = 'Unshaded: the parts of the small circles covered once; its area 8r² does not involve π.'


def solve(R=10, rate=20):
    r = Fraction(R, 2)
    v = 8 * r * r * rate
    return int(v) if v.denominator == 1 else float(v)


def check(R=10, rate=20):
    import numpy as np
    r = R / 2
    g = np.linspace(-R, R, 2001)
    X, Y = np.meshgrid(g, g)
    cs = [((X - a) ** 2 + (Y - b) ** 2 <= r * r) for a, b in ((r, 0), (-r, 0), (0, r), (0, -r))]
    cnt = sum(c.astype(int) for c in cs)
    unshaded = (cnt == 1).mean() * (2 * R) ** 2
    v = unshaded * rate
    return float(v)
