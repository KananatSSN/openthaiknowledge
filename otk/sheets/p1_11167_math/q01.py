"""ข้อ 1 — A + 5 − 7 + 3 = 12, so A = 11.

The answer is the start of a chain of steps that ends at `result`. ``check`` tries starting numbers."""

PARAMS = {'steps': [5, -7, 3], 'result': 12}
ANSWER = 11
VARIANTS = [{'result': 20}, {'steps': [6, -9, 4]}, {'steps': [10, -2, -5], 'result': 30}]


def solve(steps=[5, -7, 3], result=12):
    return result - sum(steps)


def check(steps=[5, -7, 3], result=12):
    hits = [x for x in range(-1000, 1000) if x + sum(steps) == result]
    return hits[0] if len(hits) == 1 else None
