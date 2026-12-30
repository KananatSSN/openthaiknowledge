"""ข้อ 8 — f(x) = 4x + 1 and g⁻¹(x) = 10 − x, so f⁻¹(5) = 1, g(6) = 4 and the value is 22.

``check`` searches the inputs that give 5 and 6; c is the 11."""
from fractions import Fraction

PARAMS = {'c': 11}
ANSWER = 22
VARIANTS = [{'c': 15}]


def solve(c=11):
    # f = 4x + (c − 9)/2 and g⁻¹ = −x + (c + 9)/2
    return 2 * (5 - (c - 9) / 2) / 4 + 5 * ((c + 9) / 2 - 6)


def check(c=11):
    def f(x):
        return Fraction((3 * x + c) + (5 * x - 9), 2)

    def back(x):
        return Fraction((3 * x + c) - (5 * x - 9), 2)
    xs = [Fraction(k, 8) for k in range(-200, 201)]
    p, = [x for x in xs if f(x) == 5]
    # g(6) is the number y with g⁻¹(y) = 6
    q, = [x for x in xs if back(x) == 6]
    return float(2 * p + 5 * q)
