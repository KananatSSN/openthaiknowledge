"""ข้อ 24 — (119 − 75)/5 = 8.8 is rounded up to m = 9; the class 75–83 holds n = 8 scores, so m + n = 17.

``check`` finds the smallest whole width whose five classes cover the scores."""
import math

SCORES = (76, 100, 75, 114, 99, 78, 77, 113, 101, 103, 77, 116, 84, 115, 83, 81, 89, 100, 112, 118,
          119, 108, 78, 96, 119, 88, 118, 84, 85, 86)
PARAMS = {'classes': 5, 'scores': SCORES}
ANSWER = 17
VARIANTS = [{'classes': 6}, {'classes': 7}, {'scores': SCORES[:20]}]


def solve(classes=5, scores=SCORES):
    lo = min(scores)
    m = math.ceil((max(scores) - lo) / classes)
    return m + sum(s <= lo + m - 1 for s in scores)


def check(classes=5, scores=SCORES):
    lo = min(scores)
    m = 1
    while any((s - lo) // m >= classes for s in scores):
        m += 1
    return m + sum((s - lo) // m == 0 for s in scores)
