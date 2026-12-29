"""ข้อ 2 — f(x) = |x| − 1. For x ≥ −1 the double value is at most x; for x < −1 it is −x − 2, which is greater than x: (−∞, −1).

``check`` tests a grid; the inequality is f(f(x)) > x + c."""
from fractions import Fraction

PARAMS = {'c': 0}
ANSWER = '(−∞, −1)'
VARIANTS = [{'c': 2}]


def solve(c=0):
    # −x − 2 > x + c
    return f'(−∞, −{1 + c // 2})'


def check(c=0):
    def f(x):
        return (x * x - 1) / (abs(x) + 1)
    good = [k for k in range(-1000, 1001) if f(f(Fraction(k, 50))) > Fraction(k, 50) + c]
    assert good == list(range(-1000, good[-1] + 1)) and (good[-1] + 1) % 50 == 0
    return f'(−∞, −{-(good[-1] + 1) // 50})'
