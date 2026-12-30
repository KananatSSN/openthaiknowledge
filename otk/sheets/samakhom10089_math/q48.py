"""ข้อ 48 — f(3) = (26f(2) − 19f(1))/7 lies between (−26 + 19)/7 = −1 and (104 + 57)/7 = 23.

``check`` takes a and b at the corners of the region; top is the upper bound of f(2)."""
from fractions import Fraction

PARAMS = {'top': 4}
ANSWER = '−1 ≤ f(3) ≤ 23'
VARIANTS = [{'top': 11}]


def solve(top=4):
    return f'−1 ≤ f(3) ≤ {Fraction(26 * top + 57, 7)}'


def check(top=4):
    values = []
    for i in range(21):
        for j in range(21):
            one, two = -3 + Fraction(2 * i, 20), -1 + Fraction((top + 1) * j, 20)
            a = (two - one) / 7
            values.append(27 * a - (a - one))
    return f'{min(values)} ≤ f(3) ≤ {max(values)}'.replace('-', '−')
