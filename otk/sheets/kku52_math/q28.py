"""ข้อ 28 — f(0)g(0) + f(g(0)) = −b + (1 − ab) = 10 and f⁻¹(1) = 0 gives g(0) = −b = 3, so b = −3, a = 2: f(2) + g(3) = 5 + 30 = 35.

The answer is f(2) + g(3). ``check`` searches whole a and b."""

from fractions import Fraction

PARAMS = {'first': 10, 'second': 3}
ANSWER = 35
VARIANTS = [{'first': 7}, {'second': 1}, {'first': 13, 'second': 4}]


def solve(first=10, second=3):
    b = -second
    a = Fraction(first - 1 + b, -b)
    v = 2 * a + 1 + 27 - b
    return int(v) if v.denominator == 1 else float(v)


def check(first=10, second=3):
    for a in range(-50, 51):
        for b in range(-50, 51):
            f = lambda x: a * x + 1
            g = lambda x: x ** 3 - b
            if a != 0 and f(0) * g(0) + f(g(0)) == first and 0 * 0 + g(0) == second:
                return f(2) + g(3)
    return None
