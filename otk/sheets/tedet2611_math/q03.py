"""ข้อ 3 — Ten bunches use all pink roses.

``check`` ties the bunches one by one; p is the 10 pink roses."""
PARAMS = {'p': 10}
ANSWER = 7
VARIANTS = [{'p': 13}]


def solve(p=10):
    return 15 + p + 12 - 3 * min(15, p, 12)


def check(p=10):
    left = [15, p, 12]
    while all(left):
        left = [v - 1 for v in left]
    return sum(left)

