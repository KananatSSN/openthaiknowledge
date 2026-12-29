"""ข้อ 39 — P₂₅ is at place 6.5: 72; P₇₅ is at place 19.5: 91. The difference is 19.

The answer sheet agrees with places k(n + 1)/100. ``check`` uses the statistics module."""
import statistics
from fractions import Fraction

SCORES = (60, 65, 65, 67, 70, 71, 73, 75, 76, 76, 79, 81, 83, 84, 85, 85, 88, 89, 90, 92, 95, 96, 99, 100, 100)
PARAMS = {'lo': 25, 'hi': 75}
ANSWER = 19
VARIANTS = [{'lo': 50}, {'hi': 90}, {'lo': 20, 'hi': 60}]


def solve(lo=25, hi=75):
    def p(k):
        whole, part = divmod(Fraction(k * (len(SCORES) + 1), 100), 1)
        return SCORES[whole - 1] + part * (SCORES[whole] - SCORES[whole - 1])
    return p(hi) - p(lo)


def check(lo=25, hi=75):
    p = statistics.quantiles(SCORES, n=100)
    return p[hi - 1] - p[lo - 1]
