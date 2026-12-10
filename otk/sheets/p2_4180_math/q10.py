"""ข้อ 10 — 268 + 413 = 681 = □ + 354, so □ = 327 (option 2).

The answer is the missing number. ``check`` tries every value from 0 to 999."""

PARAMS = {'a': 268, 'b': 413, 'c': 354}
ANSWER = 327
VARIANTS = [{'c': 300}, {'a': 300}, {'a': 125, 'b': 250, 'c': 99}]


def solve(a=268, b=413, c=354):
    return a + b - c


def check(a=268, b=413, c=354):
    hits = [x for x in range(1000) if a + b == x + c]
    return hits[0] if len(hits) == 1 else None
