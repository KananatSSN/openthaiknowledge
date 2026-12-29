"""ข้อ 37 — z = 2.5 for the raw score 85; the 80th percentile and the 7th decile have z < 1, and 1.50 is less.

``check`` compares the shares below each score."""
from math import erf, sqrt

PARAMS = {'raw': 85}
ANSWER = '3'
VARIANTS = [{'raw': 70}]


def solve(raw=85):
    z = (0.8416, 1.5, (raw - 60) / 10, 0.5244)
    return str(z.index(max(z)) + 1)


def check(raw=85):
    def below(z):
        return (1 + erf(z / sqrt(2))) / 2
    p = (0.8, below(1.5), below((raw - 60) / 10), 0.7)
    return str(p.index(max(p)) + 1)
