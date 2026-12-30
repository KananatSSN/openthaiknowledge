"""ข้อ 28 — 62 rounds of 15 and a 1.

``check`` writes the row; n is the row."""
PARAMS = {'n': 311}
ANSWER = 931
VARIANTS = [{'n': 313}]


def solve(n=311):
    a, b = divmod(n, 5)
    return 15 * a + b * (b + 1) // 2


def check(n=311):
    row = ('12345' * n)[:n]
    return sum(int(x) for x in row)

