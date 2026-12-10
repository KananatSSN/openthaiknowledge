"""ข้อ 9 — 36 + □ = 12 + 77 = 89, so □ = 53 (option 1).

The answer is the missing number. ``check`` tries every value from 0 to 199."""

PARAMS = {'a': 36, 'c': 12, 'd': 77}
ANSWER = 53
VARIANTS = [{'a': 40}, {'d': 80}, {'a': 15, 'c': 20, 'd': 30}]


def solve(a=36, c=12, d=77):
    return c + d - a


def check(a=36, c=12, d=77):
    hits = [x for x in range(200) if a + x == c + d]
    return hits[0] if len(hits) == 1 else None
