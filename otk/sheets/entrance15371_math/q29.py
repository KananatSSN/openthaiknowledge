"""ข้อ 29 — the data are 15, 15, 16, 19, 20: squares 4 + 4 + 1 + 4 + 9 over 5.

``check`` searches whole numbers."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement

PARAMS = {'mean': 17, 'span': 5}
ANSWER = 4.4
VARIANTS = [{'span': 6}, {'mean': 18, 'span': 8}]


def solve(mean=17, span=5):
    data = (15, 15, 16, 5 * mean - 61 - span, 15 + span)
    return F(sum((x - mean) ** 2 for x in data), 5)


def check(mean=17, span=5):
    out = set()
    for d in combinations_with_replacement(range(8, 28), 5):
        c = Counter(d)
        if d[2] == 16 and sum(d) == 5 * mean and d[4] - d[0] == span and [v for v in c if c[v] == max(c.values())] == [15]:
            out.add(F(sum(x * x for x in d), 5) - mean ** 2)
    v, = out
    return v
