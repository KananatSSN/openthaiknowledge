"""ข้อ 23 — the square takes 32 in; the triangle has base 8 and sides 10 (28 in); the rectangle is 4 wide with area 64, so 16 long
(40 in): 100 inches.

The answer is the wire's length. ``check`` builds each shape's sides."""

from fractions import Fraction

PARAMS = {'s': 8, 'more': 2}
ANSWER = 100
VARIANTS = [{'s': 10}, {'more': 3}, {'s': 6, 'more': 1}]


def solve(s=8, more=2):
    w = Fraction(s, 2)
    v = 4 * s + (s + 2 * (s + more)) + 2 * (w + s * s / w)
    return int(v) if v.denominator == 1 else float(v)


def check(s=8, more=2):
    square = [s] * 4
    tri = [s, s + more, s + more]
    w = s / 2
    ln = next(x / 2 for x in range(1, 4 * s * s) if w * x / 2 == s * s)
    rect = [w, ln, w, ln]
    v = sum(square) + sum(tri) + sum(rect)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
