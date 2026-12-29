"""ข้อ 38 — x + y = 72 − 58 = 14, and every such pair of whole numbers leaves the median at 7.

``check`` tries each pair."""
import statistics
from fractions import Fraction

KNOWN = (5, 6, 9, 6, 10, 5, 9, 8)
PARAMS = {'known': KNOWN, 'mean': (36, 5)}
ANSWER = 7
VARIANTS = [{'known': (10, 7, 3, 9, 11, 13, 4, 5), 'mean': (78, 10)}, {'known': (7, 7, 12, 10, 11, 9, 12, 3), 'mean': (90, 10)}]


def solve(known=KNOWN, mean=(36, 5)):
    left = Fraction(*mean) * 10 - sum(known)
    data = sorted((*known, left // 2, left - left // 2))            # one pair is enough: check shows the rest agree
    return Fraction(data[4] + data[5], 2)


def check(known=KNOWN, mean=(36, 5)):
    left = int(Fraction(*mean) * 10 - sum(known))
    value, = {statistics.median((*known, x, left - x)) for x in range(1, left)}
    return value
