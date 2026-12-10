"""ข้อ 10 — 15 − 7 = 8, so the blank is 7 (option 2).

The answer is the missing number. ``check`` tries every value."""

PARAMS = {'a': 15, 'result': 8}
ANSWER = 7
VARIANTS = [{'result': 6}, {'a': 18}, {'a': 12, 'result': 3}]


def solve(a=15, result=8):
    return a - result


def check(a=15, result=8):
    hits = [x for x in range(100) if a - x == result]
    return hits[0] if len(hits) == 1 else None
