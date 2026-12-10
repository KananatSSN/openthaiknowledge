"""ข้อ 16 — □ − 44 = 38 gives 82 (option 3).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'b': 44, 'result': 38}
ANSWER = 82
VARIANTS = [{'result': 50}, {'b': 30}, {'b': 19, 'result': 63}]


def solve(b=44, result=38):
    return result + b


def check(b=44, result=38):
    hits = [x for x in range(200) if x - b == result]
    return hits[0] if len(hits) == 1 else None
