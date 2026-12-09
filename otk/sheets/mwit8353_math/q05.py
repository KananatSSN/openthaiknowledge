"""ข้อ 5 — 40 heights 166…174 with counts 4, 4, 9, 3, 5, 2, 5, 8: the 20th is 169 and the 21st 171, median 170 (option 3).

The answer is the median. ``solve`` walks the cumulative counts; ``check`` lists every height.
"""

import statistics

PARAMS = {"h": (166, 167, 168, 169, 171, 172, 173, 174), "f": (4, 4, 9, 3, 5, 2, 5, 8)}
ANSWER = 170.0
VARIANTS = [{"f": (1, 1, 1, 1, 1, 1, 1, 1)}, {"f": (4, 4, 9, 4, 5, 2, 5, 8)}, {"f": (10, 1, 1, 1, 1, 1, 1, 1)}]


def solve(h=(166, 167, 168, 169, 171, 172, 173, 174), f=(4, 4, 9, 3, 5, 2, 5, 8)):
    n = sum(f)

    def kth(k):
        c = 0
        for v, m in zip(h, f):
            c += m
            if c >= k:
                return v
    return (kth((n + 1) // 2) + kth(n // 2 + 1)) / 2


def check(h=(166, 167, 168, 169, 171, 172, 173, 174), f=(4, 4, 9, 3, 5, 2, 5, 8)):
    return float(statistics.median([v for v, m in zip(h, f) for _ in range(m)]))
