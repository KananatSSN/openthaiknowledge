"""ข้อ 30 — 2, 3, 5, 8, 13, 21.

``check`` follows the age of every branch; n is the number of years."""
PARAMS = {'n': 5}
ANSWER = 21
VARIANTS = [{'n': 6}]


def solve(n=5):
    a, b = 1, 2
    for _ in range(n):
        a, b = b, a + b
    return b


def check(n=5):
    # ages at the start: the old branch may sprout in the next year, the new one a year later
    ages = [2, 1]
    for _ in range(n):
        ages = [x + 1 for x in ages] + [1 for x in ages if x >= 2]
    return len(ages)
