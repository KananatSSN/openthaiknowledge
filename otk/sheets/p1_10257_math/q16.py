"""ข้อ 16 — x + 19 − 27 = 100 gives x = 108.

The answer is the starting number. ``check`` tries starting numbers."""

PARAMS = {'add': 19, 'sub': 27, 'result': 100}
ANSWER = 108
VARIANTS = [{'result': 90}, {'add': 25}, {'add': 6, 'sub': 4, 'result': 20}]


def solve(add=19, sub=27, result=100):
    return result + sub - add


def check(add=19, sub=27, result=100):
    hits = [x for x in range(-1000, 1000) if x + add - sub == result]
    return hits[0] if len(hits) == 1 else None
