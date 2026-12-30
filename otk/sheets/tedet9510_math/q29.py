"""ข้อ 29 — The middle number is 90.

``check`` adds the even and the odd ones; d is the difference."""
PARAMS = {'d': 90}
ANSWER = 165
VARIANTS = [{'d': 99}]


def solve(d=90):
    # pairs of neighbours differ by 3, so the difference is the middle number
    return d + 25 * 3


def check(d=90):
    for first in range(3, 999, 3):
        row = [first + 3 * k for k in range(51)]
        if abs(sum(x for x in row if x % 2 == 0) - sum(x for x in row if x % 2)) == d:
            return row[-1]
    return None

