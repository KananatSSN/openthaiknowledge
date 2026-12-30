"""ข้อ 11 — 2.5, 3.5, 4.5 and 1.5 kg. The answer is the option number.

``check`` works in half kilograms; o lists the options."""
from fractions import Fraction

PARAMS = {'o': ['A', 'B', 'C', 'AB', 'ABC']}
ANSWER = 4
VARIANTS = [{'o': ['B', 'C', 'AB', 'ABC', 'A']}]


def solve(o=['A', 'B', 'C', 'AB', 'ABC']):
    w = [26, Fraction(57, 2), 32, Fraction(73, 2), 38]
    d = [b - a for a, b in zip(w, w[1:])]
    right = 'A' * (d[0] == Fraction(5, 2)) + 'B' * (d.index(max(d)) == 2) + 'C' * (d[1] == 2 * d[3])
    return o.index(right) + 1


def check(o=['A', 'B', 'C', 'AB', 'ABC']):
    one, two, three, four, five = 52, 57, 64, 73, 76
    right = set()
    if two - one == 5:
        right.add('A')
    if four - three > max(two - one, three - two, five - four):
        right.add('B')
    if three - two == 2 * (five - four):
        right.add('C')
    return next(k for k, x in enumerate(o, 1) if set(x) == right)

