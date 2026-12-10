"""ข้อ 12 — 20,000 + (2,500 − □) = 21,300 gives □ = 1,200 (option 3).

The answer is the missing number. ``check`` tries every value."""

PARAMS = {'a': 20000, 'b': 2500, 'total': 21300}
ANSWER = 1200
VARIANTS = [{'total': 21000}, {'b': 3000}, {'a': 500, 'b': 120, 'total': 575}]


def solve(a=20000, b=2500, total=21300):
    return a + b - total


def check(a=20000, b=2500, total=21300):
    for x in range(0, b + 1):
        if a + (b - x) == total:
            return x
    return None
