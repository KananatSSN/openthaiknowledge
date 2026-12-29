"""ข้อ 13 — x³ − 1 covers [0, ∞), so −10a = −2.5 and a = 1/4; ก 10ˣ = 3 gives log 3, not log 2; ข is the right inverse.

``check`` puts numbers through g and the stated inverse."""
from math import log10

PARAMS = {'low': -2.5, 'said': 2}
ANSWER = 'ข'
VARIANTS = [{'said': 3}, {'low': -5, 'said': 1}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(low=-2.5, said=2):
    a = -low / 10
    return _label((1 - a) / a == said, 1 / a == 4)


def check(low=-2.5, said=2):
    a = -low / 10

    def g(x):
        return -a * 10 ** x if x < 1 else x ** 3 - 1

    def stated(y):
        return log10(4 * abs(y)) if y < 0 else (y + 1) ** (1 / 3)
    return _label(abs(g(log10(said)) - (a - 1)) < 1e-9,
                  all(abs(stated(g(x)) - x) < 1e-9 for x in (-3, -0.7, 0, 0.99, 1, 1.5, 4)))
