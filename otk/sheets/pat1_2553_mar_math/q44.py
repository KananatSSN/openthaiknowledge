"""ข้อ 44 — 300 marks are 6 standard deviations: s = 50, x̄ = 500 and the coefficient is 10%.

``one`` and ``two`` are (mark, standard mark). ``check`` tries values of s."""
from fractions import Fraction

PARAMS = {'one': (700, 4), 'two': (400, -2)}
ANSWER = 10
VARIANTS = [{'one': (700, 1)}, {'two': (400, 0)}, {'one': (80, 2), 'two': (50, -1)}]


def solve(one, two):
    s = Fraction(one[0] - two[0], one[1] - two[1])
    return 100 * s / (one[0] - one[1] * s)


def check(one, two):
    for s in range(1, 1000):
        mean = one[0] - one[1] * s
        if mean + two[1] * s == two[0]:
            return Fraction(100 * s, mean)
    return None
