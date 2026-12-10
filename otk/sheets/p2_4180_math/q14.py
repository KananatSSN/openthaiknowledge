"""ข้อ 14 — 598 − □ = 483 gives □ = 115 (option 3).

The answer is the missing number. ``check`` tries every value from 0 to 999."""

PARAMS = {'a': 598, 'result': 483}
ANSWER = 115
VARIANTS = [{'result': 400}, {'a': 650}, {'a': 300, 'result': 123}]


def solve(a=598, result=483):
    return a - result


def check(a=598, result=483):
    hits = [x for x in range(1000) if a - x == result]
    return hits[0] if len(hits) == 1 else None
