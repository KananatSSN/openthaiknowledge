"""ข้อ 38 — Train first and another way next: 1 · 3; another way first and train next: 2 · 1; together 5.

``times`` is how often the train is used. ``check`` lists the trips."""
from itertools import product

FIRST, SECOND = ('รถยนต์', 'รถไฟ', 'เครื่องบิน'), ('เรือ', 'รถยนต์', 'รถไฟ', 'เครื่องบิน')
PARAMS = {'first': FIRST, 'second': SECOND, 'times': 1}
ANSWER = 5
VARIANTS = [{'times': 0}, {'first': (*FIRST, 'เรือ')}]


def solve(first=FIRST, second=SECOND, times=1):
    a, b = len(first) - 1, len(second) - 1      # the ways that are not the train
    return {0: a * b, 1: a + b, 2: 1}[times]


def check(first=FIRST, second=SECOND, times=1):
    return sum(1 for trip in product(first, second) if trip.count('รถไฟ') == times)
