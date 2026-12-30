"""ข้อ 25 — 3 + 5 + … + 45 come before.

``check`` writes the pattern; n is the denominator."""
PARAMS = {'n': 47}
ANSWER = 529
VARIANTS = [{'n': 45}]


def solve(n=47):
    return ((n - 1) // 2) ** 2


def check(n=47):
    row = []
    for k in range(3, n + 1, 2):
        row += [k] * k
    return row.index(n) + 1

