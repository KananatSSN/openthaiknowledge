"""ข้อ 20 — π·20²·10 against π·10²·20.

``check`` turns the volumes into thin shells; w is the side 10."""
from fractions import Fraction

PARAMS = {'w': 10}
ANSWER = 2
VARIANTS = [{'w': 5}]


def solve(w=10):
    return Fraction(20 * 20 * w, w * w * 20)


def check(w=10):
    def turn(radius, height):                    # shells
        n = 1000
        return sum(2 * (k + 0.5) * radius / n * radius / n * height for k in range(n))
    return round(turn(20, w) / turn(w, 20), 9)

