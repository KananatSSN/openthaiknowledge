"""ข้อ 37 — unfold the mirrors: the ray from A with slope BE/AB = 0.225 = 9/40 first reaches a lattice point at (40, 9), crossing 39
vertical and 8 horizontal grid lines on the way: 47 reflections.

The answer is the count. ``solve`` uses the unfolding; ``check`` bounces the ray with exact fractions."""

from fractions import Fraction

PARAMS = {'ce': Fraction(31, 40)}
ANSWER = 47
VARIANTS = [{'ce': Fraction(1, 2)}, {'ce': Fraction(2, 3)}, {'ce': Fraction(3, 7)}]


def solve(ce=Fraction(31, 40)):
    s = 1 - Fraction(ce)
    return s.denominator - 1 + s.numerator - 1


def check(ce=Fraction(31, 40)):
    x, y = Fraction(0), Fraction(0)
    dx, dy = Fraction(1), 1 - Fraction(ce)
    n = 0
    while True:
        tx = ((1 if dx > 0 else 0) - x) / dx
        ty = ((1 if dy > 0 else 0) - y) / dy
        t = min(tx, ty)
        x, y = x + t * dx, y + t * dy
        if x in (0, 1) and y in (0, 1):
            return n
        n += 1
        if tx == t:
            dx = -dx
        if ty == t:
            dy = -dy
