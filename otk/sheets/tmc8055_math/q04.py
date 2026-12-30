"""ข้อ 4 — T = 0.2(9800 − S) and S = 0.1(9800 − T) give T = 1800 and S = 800, so 7200 baht are left.

``check`` repeats the two rules until they settle; pay is the salary."""
from fractions import Fraction

PARAMS = {'pay': 9800}
ANSWER = 7200
TOL = 1e-6
VARIANTS = [{'pay': 19600}]


def solve(pay=9800):
    a, b = Fraction(1, 5), Fraction(1, 10)
    tax = (a - a * b) * pay / (1 - a * b)
    return float(pay - tax - b * (pay - tax))


def check(pay=9800):
    tax = insurance = 0.0
    for _ in range(100):
        tax, insurance = 0.2 * (pay - insurance), 0.1 * (pay - tax)
    return pay - tax - insurance

