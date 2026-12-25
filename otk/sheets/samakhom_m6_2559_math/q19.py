"""ข้อ 19 — the values go round: 3, −2, −1/3, 1/2, 3, …; they are negative for x = 4n + 2 and 4n + 3.

``first`` is f(1). The answer lists the remainders of x divided by 4. ``check`` goes 40 steps each way."""
from fractions import Fraction

PARAMS = {'first': 3}
ANSWER = (2, 3)
VARIANTS = [{'first': Fraction(1, 2)}, {'first': -2}, {'first': Fraction(-1, 5)}]


def solve(first):
    f = Fraction(first)
    values = {1: f, 2: (1 + f) / (1 - f), 3: -1 / f, 0: (f - 1) / (f + 1)}
    return tuple(sorted(r for r, v in values.items() if v < 0))


def check(first):
    values = {1: Fraction(first)}
    for x in range(1, 41):
        values[x + 1] = (1 + values[x]) / (1 - values[x])
    for x in range(1, -40, -1):
        values[x - 1] = (values[x] - 1) / (values[x] + 1)
    negative = {x for x, v in values.items() if v < 0}
    left = {x % 4 for x in negative}
    assert all((x % 4 in left) == (x in negative) for x in values)
    return tuple(sorted(left))
