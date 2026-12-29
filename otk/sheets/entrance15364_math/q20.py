"""ข้อ 20 — 7/4 · log₂ x < 7 gives (0, 16); t² − 26t − 27 ≥ 0 with t = 9ˣ gives x ≥ 3/2.

``check`` tests fine steps of x."""
from math import log

PARAMS = {'top': 7, 'm': 26}
ANSWER = '(0, 1.5)'
VARIANTS = [{'top': 1.75}, {'m': 6}]


def solve(top=7, m=26):
    t = (m + (m * m + 108) ** 0.5) / 2
    return f'(0, {round(min(2 ** (4 * top / 7), log(t) / log(9)), 6):g})'


def check(top=7, m=26):
    xs = [i / 200 for i in range(1, 6000)]

    def in_a(x):
        return log(x) / log(16) + log(x) / log(4) + log(x) / log(2) < top - 1e-12

    def in_b(x):
        return x > 20 or 3 ** (4 * x - 3) - m * 3 ** (2 * x - 3) >= 1 - 1e-9
    left = [x for x in xs if in_a(x) and not in_b(x)]
    assert left == xs[:len(left)]
    return f'(0, {left[-1] + 1 / 200:g})'
