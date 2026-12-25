"""ข้อ 5 — S = {1, −1}, the solutions of x² = 1. The others are {1}, {−1} and {0, 1}.

``eq`` is the equation of S. The answer lists the equal sets. ``check`` tests quarters from −3 to 3."""
from fractions import Fraction

PARAMS = {'eq': '|x|^3 = 1'}
ANSWER = (2,)
VARIANTS = [{'eq': 'x^3 = 1'}, {'eq': '-x^3 = 1'}, {'eq': '|x|^3 = |x|'}]


def solve(eq):
    mine = {'|x|^3 = 1': {1, -1}, 'x^3 = 1': {1}, '-x^3 = 1': {-1}, '|x|^3 = |x|': {0, 1, -1}}[eq]
    return tuple(i for i, s in enumerate(({1}, {1, -1}, {-1}, {0, 1}), 1) if s == mine)


def check(eq):
    X = [Fraction(k, 4) for k in range(-12, 13)]
    test = {'|x|^3 = 1': lambda x: abs(x) ** 3 == 1, 'x^3 = 1': lambda x: x ** 3 == 1, '-x^3 = 1': lambda x: -x ** 3 == 1,
            '|x|^3 = |x|': lambda x: abs(x) ** 3 == abs(x)}[eq]
    choices = (lambda x: x ** 3 == 1, lambda x: x * x == 1, lambda x: x ** 3 == -1, lambda x: x ** 4 == x)
    return tuple(i for i, c in enumerate(choices, 1) if [x for x in X if c(x)] == [x for x in X if test(x)])
