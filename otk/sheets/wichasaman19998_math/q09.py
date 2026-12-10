"""ข้อ 9 — with 40 students the median is the mean of the 20th and 21st scores: (62 + 60)/2 = 61.

The answer is the median, given the scores at ranks 19–21 (rank 1 the highest). ``check`` builds a whole
class around those three scores and takes its median."""

import statistics
from fractions import Fraction

PARAMS = {'n': 40, 'ranked': {19: 65, 20: 62, 21: 60}}
ANSWER = 61
VARIANTS = [{'n': 39}, {'n': 41}, {'n': 40, 'ranked': {19: 80, 20: 75, 21: 74}}]


def solve(n=40, ranked=PARAMS['ranked']):
    if n % 2:
        return ranked[(n + 1) // 2]
    return Fraction(ranked[n // 2] + ranked[n // 2 + 1], 2)


def check(n=40, ranked=PARAMS['ranked']):
    top, low = max(ranked.values()), min(ranked.values())
    scores = []
    for rank in range(1, n + 1):
        if rank in ranked:
            scores.append(ranked[rank])
        elif rank < min(ranked):
            scores.append(top + rank)                 # anything above the ranked scores
        else:
            scores.append(low - rank)
    return statistics.median(scores)
