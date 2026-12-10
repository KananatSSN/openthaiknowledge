"""ข้อ 20 — 704 − 361 = 343 = 638 − □, so □ = 295 (option 2).

The answer is the missing number. ``check`` tries every value from 0 to 999."""

PARAMS = {'a': 704, 'b': 361, 'c': 638}
ANSWER = 295
VARIANTS = [{'b': 400}, {'c': 700}, {'a': 500, 'b': 125, 'c': 600}]


def solve(a=704, b=361, c=638):
    return c - (a - b)


def check(a=704, b=361, c=638):
    hits = [x for x in range(1000) if a - b == c - x]
    return hits[0] if len(hits) == 1 else None
