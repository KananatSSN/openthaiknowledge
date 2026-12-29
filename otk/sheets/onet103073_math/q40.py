"""ข้อ 40 — 420 good ones are 7/8 of the 480 that are left, so 20 were taken out.

``check`` takes them out one at a time."""
from fractions import Fraction

PARAMS = {'good': 420, 'bad': 80, 'chance': (7, 8)}
ANSWER = 20
VARIANTS = [{'chance': (6, 7)}, {'bad': 100}, {'good': 360, 'chance': (9, 10)}]


def solve(good=420, bad=80, chance=(7, 8)):
    return good + bad - good / Fraction(*chance)


def check(good=420, bad=80, chance=(7, 8)):
    out = 0
    while Fraction(good, good + bad - out) != Fraction(*chance):
        out += 1
        assert out <= bad
    return out
