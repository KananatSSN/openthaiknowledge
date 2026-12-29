"""ข้อ 41 — A = 602, B = 1261 and C = 200, so C < A < B.

B = (n + 1)³ − n³ with n = 20. ``solve`` uses factor formulas, ``check`` the powers."""

PARAMS = {'n': 20}
ANSWER = 'C < A < B'
VARIANTS = [{'n': 10}, {'n': 5}, {'n': 14}]


def solve(n=20):
    values = {'A': 2 * (121 + 99 + 81), 'B': 3 * n * n + 3 * n + 1, 'C': 2 * 100}
    return ' < '.join(sorted(values, key=values.get))


def check(n=20):
    rows = [(11 ** 3 - 9 ** 3, 'A'), ((n + 1) ** 3 - n ** 3, 'B'), (51 ** 2 - 49 ** 2, 'C')]
    return ' < '.join(name for _, name in sorted(rows))
