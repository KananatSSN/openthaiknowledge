"""ข้อ 3 — the numbers above 5 and below 10 are 6, 7, 8, 9: four of them (option 2).

The answer is how many whole numbers lie strictly between a and b. ``check`` lists them."""

PARAMS = {'a': 5, 'b': 10}
ANSWER = 4
VARIANTS = [{'b': 12}, {'a': 2}, {'a': 10, 'b': 20}]


def solve(a=5, b=10):
    return max(0, b - a - 1)


def check(a=5, b=10):
    return len([x for x in range(a + 1, b)])
