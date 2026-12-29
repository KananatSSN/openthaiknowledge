"""ข้อ 13 — 0.75 · 82 + 0.25 · 79 = 81.25.

``check`` lists 100 students."""
import statistics
from fractions import Fraction

PARAMS = {'percent': 75, 'high': 82, 'low': 79}
ANSWER = 81.25
VARIANTS = [{'percent': 60}, {'high': 90}, {'percent': 20, 'low': 64}]


def solve(percent=75, high=82, low=79):
    return low + Fraction(percent * (high - low), 100)


def check(percent=75, high=82, low=79):
    return statistics.mean([Fraction(high)] * percent + [Fraction(low)] * (100 - percent))
