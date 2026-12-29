"""ข้อ 13 — Five years at A multiply the debt by 1.21⁵ and at B by 1.05²⁰ = (1.2155…)⁵, so all of it goes to A.

The answer is the amount borrowed from A. ``check`` compares the five printed splits."""
from fractions import Fraction

PARAMS = {'a': 21, 'b': 20}
ANSWER = 100000
VARIANTS = [{'a': 22}, {'b': 16}, {'a': 15, 'b': 14}]


def solve(a=21, b=20):
    return 100000 if 1 + a / 100 < (1 + b / 400) ** 4 else 0


def check(a=21, b=20):
    def owed(x):
        first, second = Fraction(x), Fraction(100000 - x)
        for _ in range(5):
            first += first * a / 100
            for _ in range(4):
                second += second * b / 400
        return first + second
    return min((100000, 70000, 50000, 30000, 0), key=owed)
