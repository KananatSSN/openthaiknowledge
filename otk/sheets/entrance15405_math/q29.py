"""ข้อ 29 — With x = 0 the line has y = −C/B. In 1 the slope is 1/m; 2 has no slope; a segment parallel to L keeps its length; the slope is the tangent of the angle.

``check`` tests examples."""
from fractions import Fraction as F
from math import atan, cos, pi

PARAMS = {'form': 'x'}                          # x − x₁ = m(y − y₁) in statement 1, or y − y₁ = m(x − x₁)
ANSWER = '5'
VARIANTS = [{'form': 'y'}]


def solve(form='x'):
    return '5' if form == 'x' else '1, 5'


def check(form='x'):
    R = [F(k) for k in range(-3, 4) if k]
    # a step along the line of statement 1 and its slope
    one = all((F(1) / (m * 1) if form == 'x' else m * 1) == m for m in R)
    try:
        two = F(1, 0) == 1
    except ZeroDivisionError:
        two = False
    three = all(5 * abs(cos(t)) < 5 for t in (0, pi / 6, pi / 2))
    four = all(abs(atan(m) - m) < 1e-9 for m in (1, 2))
    five = all(a * 0 + b * (-c / b) + c == 0 for a in R for b in R for c in R)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four, five), 1) if v)
