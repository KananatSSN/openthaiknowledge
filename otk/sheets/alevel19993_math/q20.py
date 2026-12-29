"""ข้อ 20 — The scores are odd and their gaps from 3 add to 0: −4 from the score −1 needs +4, so two 5s and four 3s.

Every student answers all 5 questions. ``check`` tries every set of scores."""
from itertools import combinations_with_replacement
import statistics

PARAMS = {'students': 7}
ANSWER = 4
VARIANTS = [{'students': 6}, {'students': 8}]


def solve(students=7):
    # one −1 (gap −4), a scores of 1 (gap −2), 2 + a scores of 5; 3 must be the only mode
    fits = {students - 1 - a - (2 + a) for a in range(students)
            if students - 3 - 2 * a > 2 + a}
    size, = fits
    return size


def check(students=7):
    found = set()
    for rest in combinations_with_replacement((1, 3, 5), students - 1):
        s = (-1,) + rest
        if 5 in s and sum(s) == 3 * students and statistics.median(s) == 3 and statistics.multimode(s) == [3]:
            found.add(s.count(3))
    size, = found
    return size
