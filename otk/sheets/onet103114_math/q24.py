"""ข้อ 24 — Row 50 runs from 1,226 to 1,275; its 50 numbers add up to 50 · 2,501/2 = 62,525.

``check`` writes the rows."""

PARAMS = {'row': 50}
ANSWER = 62525
VARIANTS = [{'row': 20}, {'row': 33}, {'row': 100}]


def solve(row=50):
    return row * (row * row + 1) // 2


def check(row=50):
    last = 0
    for length in range(1, row + 1):
        numbers = range(last + 1, last + length + 1)
        last += length
    return sum(numbers)
