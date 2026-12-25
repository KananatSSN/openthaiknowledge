"""ข้อ 20 — the standard marks of all 30 add to 0, so the last one is −2.5: 60 − 25 = 35.

``mean``, ``sd`` and ``others`` are the 60, 10 and 2.5. ``check`` adds the marks themselves."""
from fractions import Fraction

PARAMS = {'mean': 60, 'sd': 10, 'others': Fraction(5, 2)}
ANSWER = 35
VARIANTS = [{'others': Fraction(-1, 2)}, {'sd': 4}, {'mean': 72, 'others': 1}]


def solve(mean, sd, others):
    return mean - others * sd


def check(mean, sd, others):
    rest = 29 * mean + others * sd                        # the total of the 29 marks
    return 30 * mean - rest
