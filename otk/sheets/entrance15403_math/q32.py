"""ข้อ 32 — With u = (log 2)ˣ: y = (7u² − 5)/(5 − 14u²), so u² = 5(y + 1)/(7(1 + 2y)).

``check`` starts from x, works out y and tests the options."""
from math import log, log10, sqrt

PARAMS = {'s': 1}                               # y, or −y, on the left
ANSWER = '1'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return '1' if s == 1 else '2'               # −y in option 1: 5(1 − y)/(7(1 − 2y)); see check


def check(s=1):
    b, ok = log10(2), {'1', '2', '3', '4'}
    for x in (-1.2, 0.2, 1.5):
        u = b ** x
        y = s * (7 * u - 5 / u) / (5 / u - 14 * u)
        q = (5 * (y + 1) / (7 * (1 + 2 * y)), 5 * (y - 1) / (7 * (1 - 2 * y)) * (1 if s == 1 else -1),
             7 * (y + 1) / (5 * (1 + 2 * y)), 7 * (y - 1) / (5 * (1 - 2 * y)))
        for i, v in enumerate(q, 1):
            if v <= 0 or abs(log(sqrt(v)) / log(b) - x) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or '5'
