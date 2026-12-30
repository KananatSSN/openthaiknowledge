"""ข้อ 6 — The brackets open in turn to x − 1, 1, x − 1, 1, x − 1, so x − 1 = 1 and x = 2.

``check`` puts numbers in; right is the 1 on the right side."""
PARAMS = {'right': 1}
ANSWER = 2
VARIANTS = [{'right': 5}]


def solve(right=1):
    return right + 1


def check(right=1):
    for x in range(-50, 51):
        v = 1
        for _ in range(5):
            v = x - v
        if v == right:
            return x

