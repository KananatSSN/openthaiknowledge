"""ข้อ 12 — The diagonals of a rhombus cross at right angles, so ∠กฉข is no acute angle. The answer is the option number.

``check`` measures with coordinates; order gives the statements in the order of the options."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'order': ('acute', 'equal', 'parallel', 'isosceles')}
ANSWER = 1
VARIANTS = [{'order': ('equal', 'parallel', 'acute', 'isosceles')}]


def solve(order=('acute', 'equal', 'parallel', 'isosceles')):
    return order.index('acute') + 1


def check(order=('acute', 'equal', 'parallel', 'isosceles')):
    k, j, n = 0j, 1 + 0j, 2 + 0j
    c = j + rect(1, radians(60))
    b = c - 1
    f = (k + c) / 2                                           # the middle of กค is also the middle of ขจ
    assert abs(f - (b + j) / 2) < 1e-9
    angle = degrees(abs(phase((k - f) / (b - f))))
    ok = {'acute': angle < 90 - 1e-9, 'equal': abs(abs(b - k) - abs(c - n)) < 1e-9, 'parallel': abs((c - b).imag) < 1e-9, 'isosceles': abs(abs(k - j) - abs(c - j)) < 1e-9}
    return next(i for i, s in enumerate(order, 1) if not ok[s])

