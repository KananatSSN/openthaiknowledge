"""ข้อ 15 — 82 − □ = 43 gives 39 (option 2).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'a': 82, 'result': 43}
ANSWER = 39
VARIANTS = [{'result': 50}, {'a': 90}, {'a': 61, 'result': 17}]


def solve(a=82, result=43):
    return a - result


def check(a=82, result=43):
    hits = [x for x in range(200) if a - x == result]
    return hits[0] if len(hits) == 1 else None
