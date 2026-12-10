"""ข้อ 4 — □ + 69 = 88 gives 19 (option 1).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'b': 69, 'total': 88}
ANSWER = 19
VARIANTS = [{'total': 95}, {'b': 54}, {'b': 37, 'total': 70}]


def solve(b=69, total=88):
    return total - b


def check(b=69, total=88):
    hits = [x for x in range(200) if x + b == total]
    return hits[0] if len(hits) == 1 else None
