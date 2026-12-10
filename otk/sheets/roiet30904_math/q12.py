"""ข้อ 12 — up 3/5 of the stairs, down 2/3 of the part below (to 1/5), up 5/8 of the rest (to 7/10): 3/10 of the stairs is 27 steps, so 90.

The answer is the number of steps. ``solve`` uses fractions; ``check`` walks staircases of each length."""

from fractions import Fraction

PARAMS = {'left': 27}
ANSWER = 90
VARIANTS = [{'left': 9}, {'left': 30}, {'left': 3}]


def solve(left=27):
    pos = Fraction(3, 5)
    pos -= Fraction(2, 3) * pos
    pos += Fraction(5, 8) * (1 - pos)
    n = left / (1 - pos)
    return int(n) if n.denominator == 1 else float(n)


def check(left=27):
    for N in range(1, 10 ** 5):
        up = Fraction(3 * N, 5)
        down = Fraction(2, 3) * up
        pos = up - down
        pos += Fraction(5, 8) * (N - pos)
        if N - pos == left:
            return N
    return None
