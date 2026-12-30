"""ข้อ 27 — The row sums are 2¹⁶ and 2²⁵.

``check`` builds the rows; m is the row 26."""
PARAMS = {'m': 26}
ANSWER = 512
VARIANTS = [{'m': 22}]


def solve(m=26):
    return 2 ** (m - 17)


def check(m=26):
    row, sums = [1], [0]
    for _ in range(m):
        sums.append(sum(row))
        row = [a + b for a, b in zip([0] + row, row + [0])]
    return sums[m] // sums[17]

