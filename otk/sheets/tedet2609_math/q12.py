"""ข้อ 12 — Half of the difference 11 − 3.

``check`` gives cookies one by one; m is the 11 cookies of Lily."""
PARAMS = {'m': 11}
ANSWER = 4
VARIANTS = [{'m': 13}]


def solve(m=11):
    return (m - 3) // 2


def check(m=11):
    brother, given = 3, 0
    while m > brother:
        m, brother, given = m - 1, brother + 1, given + 1
    return given if m == brother else None

