"""ข้อ 5 — 37,278 − 36,286.

``check`` compares box by box; b is the number of boxes with 100 mangosteens."""
PARAMS = {'b': 356}
ANSWER = 992
VARIANTS = [{'b': 358}]


def solve(b=356):
    return abs(100 * b + 680 + 6 - 34000 - 3200 - 78)


def check(b=356):
    fruit = sum([100] * b + [10] * 68) + 6
    other = sum([1000] * 34 + [100] * 32) + 78
    return max(fruit, other) - min(fruit, other)

