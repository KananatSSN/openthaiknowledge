"""ข้อ 13 — The mode 75 gives b = 5; the middle marks 69 and 70 + a have mean 71, so a = 3: the range is 85 − 63 = 22.

``check`` tries every pair of digits."""
import statistics
from fractions import Fraction

PARAMS = {'median': 71, 'mode': 75}
ANSWER = 22
VARIANTS = [{'mode': 78}, {'median': 70}, {'median': (141, 2), 'mode': 77}]


def solve(median=71, mode=75):
    m = Fraction(*median) if isinstance(median, tuple) else Fraction(median)
    b, a = mode - 70, 2 * m - 69 - 70
    return 80 + b - (60 + a)


def check(median=71, mode=75):
    m = Fraction(*median) if isinstance(median, tuple) else median
    spans = set()
    for a in range(6):
        for b in range(max(a, 1), 10):
            d = [60 + a, 65, 66, 67, 68, 69, 70 + a, 70 + b, 70 + b, 70 + b, 81, 80 + b]
            if statistics.median([Fraction(x) for x in d]) == m and statistics.multimode(d) == [mode]:
                spans.add(max(d) - min(d))
    span, = spans
    return span
