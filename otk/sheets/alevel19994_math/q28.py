"""ข้อ 28 — The points are 2·3 + 3·4 + 3·3 + 4·3 = 39 for 12 credits: 3.25.

``check`` lists one grade per credit."""
import statistics
from fractions import Fraction

PARAMS = {'credits': (2, 3, 3, 4), 'grades': (3, 4, 3, 3)}
ANSWER = 3.25
VARIANTS = [{'grades': (4, 4, 3, 3)}, {'credits': (1, 3, 2, 2)}, {'grades': (2, 1, 4, 3)}]


def solve(credits=(2, 3, 3, 4), grades=(3, 4, 3, 3)):
    return Fraction(sum(c * g for c, g in zip(credits, grades)), sum(credits))


def check(credits=(2, 3, 3, 4), grades=(3, 4, 3, 3)):
    return statistics.mean([Fraction(g) for c, g in zip(credits, grades) for _ in range(c)])
