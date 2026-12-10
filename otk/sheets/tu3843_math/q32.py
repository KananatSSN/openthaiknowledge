"""ข้อ 32 — A(7, 4), B(7, −4), C(−7, −4), D(−7, 4) and E(−4, 7) (reflection in y = −x): the pentagon's area is 112 + 21 = 133.

The answer is the area. The second 'E' is read as D, as the transcript does. ``check`` adds the rectangle and the triangle."""

from fractions import Fraction

PARAMS = {'A': (7, 4)}
ANSWER = 133
VARIANTS = [{'A': (5, 3)}, {'A': (6, 2)}, {'A': (9, 4)}]
NOTE = 'Variants keep x > y so E lies above AD.'


def solve(A=(7, 4)):
    x, y = A
    pts = [(x, y), (x, -y), (-x, -y), (-x, y), (-y, x)]
    v = Fraction(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(A=(7, 4)):
    x, y = A
    rect = (2 * x) * (2 * y)
    # triangle A, D, E: base AD along y = y, apex E at height x above it
    tri = 0.5 * (2 * x) * (x - y)
    v = rect + tri
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
