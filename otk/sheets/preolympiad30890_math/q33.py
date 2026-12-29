"""ข้อ 33 — x⁵ − 1 = (x − 1)(x⁴ + x³ + x² + x + 1), so |a + b + c + d| = 4.

x⁵ − 1 becomes xⁿ − 1 and the last coefficient 1 is left out. ``check`` divides synthetically."""

PARAMS = {'n': 5}
ANSWER = 4
VARIANTS = [{'n': 4}, {'n': 7}, {'n': 10}]


def solve(n=5):
    return n - 1


def check(n=5):
    row, value = [], 0
    for c in [1] + [0] * (n - 1) + [-1]:
        value += c
        row.append(value)
    assert row[-1] == 0
    return abs(sum(row[:-2]))
