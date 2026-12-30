"""ข้อ 12 — Multiples of 12 alternate with 13, 39, 65, 91, 117.

``check`` continues both rows; d is the step 26."""
PARAMS = {'d': 26}
ANSWER = 156
VARIANTS = [{'d': 20}]


def solve(d=26):
    return (13 + 2 * d) + (13 + 3 * d)


def check(d=26):
    row = [12, 13]
    while len(row) < 10:
        row += [row[-2] + 12, row[-1] + d]
    assert row[4] == 36 and row[6] == 48
    return row[5] + row[7]

