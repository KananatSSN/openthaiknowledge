"""ข้อ 14 — 52 = 64 − □ gives 12 (option 1).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'a': 64, 'result': 52}
ANSWER = 12
VARIANTS = [{'result': 40}, {'a': 70}, {'a': 95, 'result': 58}]


def solve(a=64, result=52):
    return a - result


def check(a=64, result=52):
    hits = [x for x in range(200) if a - x == result]
    return hits[0] if len(hits) == 1 else None
