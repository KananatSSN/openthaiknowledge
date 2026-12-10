"""ข้อ 4.2 — P(all right by guessing) for the papers (choices per question): 1/4⁴ = 1/256, 1/3⁵ = 1/243, 1/(4²3³) = 1/432, 1/(4³3²) = 1/576;
from least to most likely: papers 4, 3, 1, 2.

The answer is the order. ``solve`` sorts by the product of the choice counts; ``check`` sorts by the summed logarithms of the
probabilities.
"""

import math

PARAMS = {"papers": ((4, 4, 4, 4), (3, 3, 3, 3, 3), (4, 4, 3, 3, 3), (4, 4, 4, 3, 3))}
ANSWER = (4, 3, 1, 2)
VARIANTS = [{"papers": ((2, 2, 2), (3, 3), (5,))}, {"papers": ((4, 4), (3, 3, 3), (2, 2, 2, 2, 2))}, {"papers": ((6,), (2, 2), (3,))}]


def solve(papers=((4, 4, 4, 4), (3, 3, 3, 3, 3), (4, 4, 3, 3, 3), (4, 4, 4, 3, 3))):
    def ways(p):
        out = 1
        for c in p:
            out *= c
        return out

    return tuple(i + 1 for i in sorted(range(len(papers)), key=lambda i: -ways(papers[i])))


def check(papers=((4, 4, 4, 4), (3, 3, 3, 3, 3), (4, 4, 3, 3, 3), (4, 4, 4, 3, 3))):
    return tuple(i + 1 for i in sorted(range(len(papers)), key=lambda i: sum(math.log(1 / c) for c in papers[i])))
