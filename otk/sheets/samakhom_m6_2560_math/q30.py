"""ข้อ 30 — before the way out 21 seconds go into steps of 3, 5 and 7, in any order: the sum is 737/4⁸.

``total`` is the 30. ``solve`` uses the numbers of each step; ``check`` builds the chance second by second."""
from fractions import Fraction
from math import factorial

PARAMS = {'total': 30}
ANSWER = Fraction(737, 4 ** 8)
VARIANTS = [{'total': 9}, {'total': 24}, {'total': 40}]


def solve(total):
    out, rest = Fraction(0), total - 9
    for a in range(rest // 3 + 1):
        for b in range((rest - 3 * a) // 5 + 1):
            if (rest - 3 * a - 5 * b) % 7 == 0:
                c = (rest - 3 * a - 5 * b) // 7
                out += Fraction(factorial(a + b + c) // (factorial(a) * factorial(b) * factorial(c)), 4 ** (a + b + c + 1))
    return out


def check(total):
    here = [Fraction(1)]                                  # the chance of being in the room at each second
    for t in range(1, total + 1):
        here.append(sum(here[t - s] for s in (3, 5, 7) if s <= t) / 4)
    return here[total - 9] / 4
