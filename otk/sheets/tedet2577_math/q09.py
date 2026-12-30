"""ข้อ 9 — (3x − 20) + (2x + 10) = 90.

``check`` tries the values; a is the 20."""
PARAMS = {'a': 20}
ANSWER = 20
VARIANTS = [{'a': 25}]


def solve(a=20):
    return (90 + a - 10) // 5


def check(a=20):
    # the slanted line rises by 3x - a on both sides of the crossing
    return next(x for x in range(1, 90) if 3 * x - a > 0 and 90 - (3 * x - a) == 2 * x + 10)

