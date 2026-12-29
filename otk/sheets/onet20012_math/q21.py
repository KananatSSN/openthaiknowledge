"""ข้อ 21 — Two years on, the fifth of the nine is 33; with 26 and 35 added it is the 6th of 11, still the median: option 1.

Quartiles stand at r(n + 1)/4. The answer is the option number. ``check`` finds nine ages that give each plot."""
import statistics
from itertools import combinations_with_replacement

OPTIONS = ((26, 29, 33, 34, 36), (26, 29, 31, 34, 36), (26, 28, 31, 33, 35), (26, 29, 32, 34, 35), (26, 29, 32, 34, 36))
PARAMS = {'box': (25, 27, 31, 32, 34), 'options': OPTIONS}
ANSWER = 1
VARIANTS = [{'options': OPTIONS[1:3] + OPTIONS[:1]}, {'box': (25, 27, 30, 32, 34), 'options': (OPTIONS[4], OPTIONS[0])}]


def solve(box=(25, 27, 31, 32, 34), options=OPTIONS):
    # one new person below the median and one above: the median only grows by 2
    option, = [i for i, o in enumerate(options, 1) if o[2] == box[2] + 2]
    return option


def check(box=(25, 27, 31, 32, 34), options=OPTIONS):
    lo, q1, mid, q3, hi = box
    seen = set()
    for x2, x3, x4 in combinations_with_replacement(range(lo, mid + 1), 3):
        if x2 + x3 != 2 * q1:
            continue
        for x6, x7, x8 in combinations_with_replacement(range(mid, hi + 1), 3):
            if x7 + x8 != 2 * q3:
                continue
            new = sorted([x + 2 for x in (lo, x2, x3, x4, mid, x6, x7, x8, hi)] + [26, 35])
            a, b, c = statistics.quantiles(new, n=4)
            seen.add((new[0], a, b, c, new[-1]))
    option, = [i for i, o in enumerate(options, 1) if o in seen]
    return option
