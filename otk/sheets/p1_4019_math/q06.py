"""ข้อ 6 — 66 = 28 + □ gives 38 (option 2).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'b': 28, 'total': 66}
ANSWER = 38
VARIANTS = [{'total': 75}, {'b': 19}, {'b': 44, 'total': 90}]


def solve(b=28, total=66):
    return total - b


def check(b=28, total=66):
    hits = [x for x in range(200) if b + x == total]
    return hits[0] if len(hits) == 1 else None
