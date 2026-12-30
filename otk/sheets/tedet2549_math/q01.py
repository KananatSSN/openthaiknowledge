"""ข้อ 1 — Three 3s in each group of five and one more.

``check`` writes the pattern out; n is the 121."""
PARAMS = {'n': 121}
ANSWER = 73
VARIANTS = [{'n': 144}]


def solve(n=121):
    return n // 5 * 3 + (0, 1, 1, 2, 3)[n % 5]


def check(n=121):
    row = []
    while len(row) < n:
        row += [3, 6, 3, 3, 9]
    return row[:n].count(3)

