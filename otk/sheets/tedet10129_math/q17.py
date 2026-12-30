"""ข้อ 17 — 424 − 387.

``check`` tries a number for primary 5; a is the number in primary 3."""
PARAMS = {'a': 424}
ANSWER = 37
VARIANTS = [{'a': 430}]


def solve(a=424):
    return abs(a - 387)


def check(a=424):
    five = 300
    six = next(x for x in range(999) if a + five == 387 + x)
    return abs(five - six)

