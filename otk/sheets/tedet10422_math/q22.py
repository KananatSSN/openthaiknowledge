"""ข้อ 22 — 49 numbers come before the first 16.

``check`` writes the numbers; n is the place."""
PARAMS = {'n': 50}
ANSWER = 16
VARIANTS = [{'n': 49}]


def solve(n=50):
    k = 1
    while k * k < n:
        k += 1
    return 2 * k


def check(n=50):
    row = []
    k = 1
    while len(row) < n:
        row += [2 * k] * (2 * k - 1)
        k += 1
    return row[n - 1]

