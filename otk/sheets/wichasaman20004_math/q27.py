"""ข้อ 27 — sorted, the known scores are 45, 49, 65, 65, 70, 72, 78, 86, 91, 91, 92; a median of 73 for twelve scores needs the 6th and
7th to average 73, i.e. 72 and x with 72 ≤ x ≤ 78, so x = 74.

The answer is x. ``solve`` pairs x with the known middle score; ``check`` tries every score."""

import statistics

PARAMS = {'known': (70, 65, 49, 91, 72, 86, 78, 91, 92, 65, 45), 'median': 73}
ANSWER = 74
VARIANTS = [{'median': 74}, {'known': (10, 20, 30, 40, 50), 'median': 33}, {'known': (5, 6, 8, 12, 13, 20, 21), 'median': 11}]


def solve(known=PARAMS['known'], median=73):
    d = sorted(known)
    k = len(d) // 2                                   # 2k + 1 known; with x the middle pair is d[k] and x
    x = 2 * median - d[k]
    # at either end every x beyond it works too, so the answer is unique only strictly inside
    return x if d[k - 1] < x < d[k + 1] else None


def check(known=PARAMS['known'], median=73):
    hits = [x for x in range(0, 201) if statistics.median(list(known) + [x]) == median]
    return hits[0] if len(hits) == 1 else None
