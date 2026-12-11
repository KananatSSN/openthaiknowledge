"""ข้อ 17 — row n holds 2n − 1 numbers and ends with n²; 99² = 9801 < 9999 ≤ 10000 = 100², so 9,999 is in row 100.

The answer is the row of N. ``check`` walks the rows."""

import math

PARAMS = {'N': 9999}
ANSWER = 100
VARIANTS = [{'N': 2500}, {'N': 2501}, {'N': 1}]


def solve(N=9999):
    return math.isqrt(N - 1) + 1


def check(N=9999):
    row, last = 0, 0
    while last < N:
        row += 1
        last += 2 * row - 1
    return row
