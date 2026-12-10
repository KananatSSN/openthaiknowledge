"""ข้อ 2.8 — the Koch snowflake adds 3·4^(k−1) triangles of 1/9^k of the area at step k: 729 + 243 + 108 + 48 = 1128.

The answer is the area of figure ``fig``. ``check`` builds the snowflake's outline with complex numbers and uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'area': 729, 'fig': 4}
ANSWER = 1128
VARIANTS = [{'fig': 3}, {'area': 6561}, {'fig': 5, 'area': 6561}]


def solve(area=729, fig=4):
    v = Fraction(area)
    for k in range(1, fig):
        v += 3 * 4 ** (k - 1) * Fraction(area, 9 ** k)
    return int(v) if v.denominator == 1 else float(v)


def check(area=729, fig=4):
    import cmath
    import math
    s = math.sqrt(4 * area / math.sqrt(3))
    pts = [0j, complex(s, 0), s * cmath.exp(1j * math.pi / 3)]
    rot = cmath.exp(-1j * math.pi / 3)
    for _ in range(fig - 1):
        new = []
        for a, b in zip(pts, pts[1:] + pts[:1]):
            d = (b - a) / 3
            new += [a, a + d, a + d + d * rot, a + 2 * d]
        pts = new
    A = abs(sum((p.real * q.imag - q.real * p.imag) for p, q in zip(pts, pts[1:] + pts[:1]))) / 2
    return int(round(A)) if abs(A - round(A)) < 1e-6 else A
