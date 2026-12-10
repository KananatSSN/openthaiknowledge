"""ข้อ 4 — □ + 433 = 796 gives □ = 363 (option 1).

The answer is the missing number. ``check`` tries every value from 0 to 999."""

PARAMS = {'b': 433, 'total': 796}
ANSWER = 363
VARIANTS = [{'total': 800}, {'b': 250}, {'b': 99, 'total': 300}]


def solve(b=433, total=796):
    return total - b


def check(b=433, total=796):
    hits = [x for x in range(1000) if x + b == total]
    return hits[0] if len(hits) == 1 else None
