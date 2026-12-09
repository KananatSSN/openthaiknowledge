"""ข้อ 19 — S is two three-quarter rings of radii 7 and 14: 2·¾·(22/7)·147 = 693; T is 35 × 7 + 7 × 42 = 539; M is two 7 × 49
bars and two strokes of 14 × 14: 1078. |S| + |T| − |M| = 154.

The answer is the expression with π = 22/7. The letters are read from the figure as the transcript describes them. ``check`` uses the
shoelace formula on the letters' outlines."""

from fractions import Fraction

PARAMS = {'r': 7, 'R': 14, 'h': 49}
ANSWER = 154
VARIANTS = [{'h': 56}, {'r': 6, 'R': 12}, {'h': 63, 'r': 7, 'R': 14}]
NOTE = "The letters' dimensions are read from the figure as the transcript describes them."


def solve(r=7, R=14, h=49):
    S = 2 * Fraction(3, 4) * Fraction(22, 7) * (R * R - r * r)
    T = (2 * R + r) * r + r * (h - r)
    M = 2 * r * h + 2 * R * R
    v = S + T - M
    return int(v) if v.denominator == 1 else float(v)


def check(r=7, R=14, h=49):
    shoe = lambda P: abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(P, P[1:] + P[:1]))) / 2
    W = 2 * R + r
    T = shoe([(0, h), (W, h), (W, h - r), (R + r, h - r), (R + r, 0), (R, 0), (R, h - r), (0, h - r)])
    bars = 2 * shoe([(0, 0), (r, 0), (r, h), (0, h)])
    stroke = shoe([(r, h), (r + R, h - R), (r + R, h - 2 * R), (r, h - R)])
    M = bars + 2 * stroke
    S = 2 * 0.75 * 22 / 7 * (R * R - r * r)
    v = S + T - M
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
