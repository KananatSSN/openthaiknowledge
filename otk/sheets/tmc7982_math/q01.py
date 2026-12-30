"""ข้อ 1 — With logarithms to the base i: 2 log 3 + log 4 − 2 log 6 = log(36/36) = 0.

``check`` takes several values of i; q is the base 6."""
from math import log

PARAMS = {'q': 6}
ANSWER = 0
VARIANTS = [{'q': 3}]


def solve(q=6):
    # q = 3: log_i 4 is left, reported as its multiple of log_i 2
    p, twos = 36 / q ** 2, 0
    while p > 1:
        p /= 2
        twos += 1
    return twos


def check(q=6):
    values = set()
    for i in (2, 5, 11.5):
        t, m, c = log(i) / log(3), log(i) / log(4), log(i) / log(q)
        values.add(round((2 / t + 1 / m - 2 / c) * log(i) / log(2), 9))
    assert len(values) == 1
    return values.pop() + 0.0
