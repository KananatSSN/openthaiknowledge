"""ข้อ 5 — 93 = □ + 37 gives 56 (option 1).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'b': 37, 'total': 93}
ANSWER = 56
VARIANTS = [{'total': 80}, {'b': 45}, {'b': 18, 'total': 61}]


def solve(b=37, total=93):
    return total - b


def check(b=37, total=93):
    hits = [x for x in range(200) if x + b == total]
    return hits[0] if len(hits) == 1 else None
