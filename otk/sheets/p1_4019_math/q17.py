"""ข้อ 17 — 15 = □ − 27 gives 42 (option 2).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'b': 27, 'result': 15}
ANSWER = 42
VARIANTS = [{'result': 30}, {'b': 35}, {'b': 8, 'result': 61}]


def solve(b=27, result=15):
    return result + b


def check(b=27, result=15):
    hits = [x for x in range(200) if x - b == result]
    return hits[0] if len(hits) == 1 else None
