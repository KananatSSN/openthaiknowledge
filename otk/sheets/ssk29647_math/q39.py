"""ข้อ 2.4 — translations and reflections keep area; ABC has base BC = 1 and height 2: area 1.

The answer is the area. ``check`` maps the triangle and uses the shoelace formula."""

from fractions import Fraction

PARAMS = {'A': (3, 1), 'B': (2, -1), 'C': (1, -1), 'A2': (-3, -2), 'line': -1}
ANSWER = 1
VARIANTS = [{'C': (0, -1)}, {'A': (3, 3)}, {'B': (4, -1)}]


def solve(A=(3, 1), B=(2, -1), C=(1, -1), A2=(-3, -2), line=-1):
    v = Fraction(abs((B[0] - A[0]) * (C[1] - A[1]) - (C[0] - A[0]) * (B[1] - A[1])), 2)
    return int(v) if v.denominator == 1 else float(v)


def check(A=(3, 1), B=(2, -1), C=(1, -1), A2=(-3, -2), line=-1):
    t = (A2[0] - A[0], A2[1] - A[1])
    pts = [(p[0] + t[0], p[1] + t[1]) for p in (A, B, C)]
    pts = [(x, 2 * line - y) for x, y in pts]
    v = Fraction(abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))), 2)
    return int(v) if v.denominator == 1 else float(v)
