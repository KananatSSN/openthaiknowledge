"""ข้อ 8 — 32 + 68 = 100 = 41 + □, so □ = 59 (option 3).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'a': 32, 'b': 68, 'c': 41}
ANSWER = 59
VARIANTS = [{'c': 50}, {'a': 40}, {'a': 25, 'b': 35, 'c': 18}]


def solve(a=32, b=68, c=41):
    return a + b - c


def check(a=32, b=68, c=41):
    hits = [x for x in range(200) if a + b == c + x]
    return hits[0] if len(hits) == 1 else None
