"""ข้อ 15 — There are only two orange balls. The answer is the option number.

``check`` lists all draws; o is the number of orange balls."""
from itertools import combinations

PARAMS = {'o': 2}
ANSWER = 4
VARIANTS = [{'o': 1}]


def solve(o=2):
    return 4 if o == 2 else 2


def check(o=2):
    draws = {sum(d) for d in combinations([1] * o + [0] * 3, 3)}
    return next(k for k, n in enumerate((1, 2, 0, 3), 1) if n not in draws)

