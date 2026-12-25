"""ข้อ 17 — f is a triangle wave with period 1 and area ¼ in each period: 4030/4 = 1007.5.

``n`` is the 2015 and ``shift`` the 2558. ``check`` adds trapezoids between the corners."""
import math
from fractions import Fraction

PARAMS = {'n': 2015, 'shift': 2558}
ANSWER = Fraction(2015, 2)
VARIANTS = [{'n': 1}, {'n': 7, 'shift': 0}, {'n': Fraction(5, 2), 'shift': 3}]


def solve(n, shift):
    return Fraction(2 * n) / 4


def check(n, shift):
    def f(x):
        part = x - math.floor(x)
        return part if part <= Fraction(1, 2) else 1 - part
    total, x = 0, Fraction(-n)
    while x < n:
        total += (f(x + shift) + f(x + Fraction(1, 2) + shift)) / 4
        x += Fraction(1, 2)
    return total
