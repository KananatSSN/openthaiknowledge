"""ข้อ 7 — 0.2 · 85 + 0.4 · 65 + 0.4 · 70 = 17 + 26 + 28 = 71.

The answer is the weighted percentage. ``check`` converts each part to points out of its weight first."""

from fractions import Fraction

PARAMS = {'scores': (85, 65, 70), 'weights': (20, 40, 40)}
ANSWER = 71
VARIANTS = [{'scores': (90, 80, 50)}, {'weights': (10, 30, 60)}, {'scores': (100, 0, 50), 'weights': (25, 25, 50)}]


def solve(scores=(85, 65, 70), weights=(20, 40, 40)):
    return Fraction(sum(s * w for s, w in zip(scores, weights)), sum(weights))


def check(scores=(85, 65, 70), weights=(20, 40, 40)):
    return sum(Fraction(s, 100) * w for s, w in zip(scores, weights)) * 100 / sum(weights)
