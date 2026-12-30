"""ข้อ 15 — 10 pupils are left.

``check`` makes the groups one by one; n is the 34."""
PARAMS = {'n': 34}
ANSWER = 2
VARIANTS = [{'n': 44}]


def solve(n=34):
    return (n - 4 * 6) // 5


def check(n=34):
    left = n
    for _ in range(4):
        left -= 6
    groups = 0
    while left > 0:
        left -= 5
        groups += 1
    return groups if left == 0 else None

