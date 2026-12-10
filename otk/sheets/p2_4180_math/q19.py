"""ข้อ 19 — 938 − □ = 64 gives □ = 874 (option 3).

The answer is the missing number. ``check`` tries every value from 0 to 999."""

PARAMS = {'a': 938, 'result': 64}
ANSWER = 874
VARIANTS = [{'result': 100}, {'a': 999}, {'a': 500, 'result': 37}]


def solve(a=938, result=64):
    return a - result


def check(a=938, result=64):
    hits = [x for x in range(1000) if a - x == result]
    return hits[0] if len(hits) == 1 else None
