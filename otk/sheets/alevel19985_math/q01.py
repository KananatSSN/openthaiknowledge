"""ข้อ 1 — 60/x − 60/(x + 2) = 2.5 gives x = 6; the usual 10 km at 2 minutes more each takes 20 minutes longer.

``check`` tries paces in tenths."""
import math
from fractions import Fraction

PARAMS = {'time': 60, 'slower': 2, 'less': 2.5}
ANSWER = 20
VARIANTS = [{'slower': 1, 'less': 2}, {'slower': 3, 'less': 1}, {'time': 90, 'slower': 1, 'less': 3}]


def solve(time=60, slower=2, less=2.5):
    x = (-slower + math.sqrt(slower ** 2 + 4 * time * slower / less)) / 2
    return time / x * slower


def check(time=60, slower=2, less=2.5):
    for k in range(1, 1000):
        x = Fraction(k, 10)
        if time / x - time / (x + slower) == Fraction(less):
            usual = time / x
            return usual * (x + slower) - time
