"""ข้อ 13 — กจ is the height of the equilateral triangle, so กขจ has a right angle. The answer is the option number.

``check`` measures with coordinates; order gives the statements in the order of the options."""
from math import sqrt

PARAMS = {'order': ('trapezium', 'rhombus', 'isosceles', 'acute')}
ANSWER = 4
VARIANTS = [{'order': ('trapezium', 'acute', 'isosceles', 'rhombus')}]


def solve(order=('trapezium', 'rhombus', 'isosceles', 'acute')):
    return order.index('acute') + 1


def check(order=('trapezium', 'rhombus', 'isosceles', 'acute')):
    b, c, a = 0j, 2 + 0j, 1 + 1j * sqrt(3)
    d, e, f = (a + b) / 2, (b + c) / 2, (a + c) / 2

    def dot(u, v):
        return u.real * v.real + u.imag * v.imag
    sides = [abs(a - d), abs(d - e), abs(e - f), abs(f - a)]
    ok = {'trapezium': abs(((e - f) / (b - a)).imag) < 1e-9, 'rhombus': max(sides) - min(sides) < 1e-9, 'isosceles': abs(sides[0] - sides[1]) < 1e-9,
          'acute': min(dot(b - a, e - a), dot(a - b, e - b), dot(a - e, b - e)) > 1e-9}
    return next(k for k, s in enumerate(order, 1) if not ok[s])

