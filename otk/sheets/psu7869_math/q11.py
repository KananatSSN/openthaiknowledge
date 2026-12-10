"""ข้อ 11 — 6 rows become 4 rows of 12: 48 pupils.

The answer is the number of pupils. ``check`` tries every class size."""

PARAMS = {'rows': 6, 'per': 12, 'fewer': 2}
ANSWER = 48
VARIANTS = [{'per': 9}, {'fewer': 3}, {'rows': 8, 'per': 12}]


def solve(rows=6, per=12, fewer=2):
    return (rows - fewer) * per


def check(rows=6, per=12, fewer=2):
    return next(n for n in range(1, 10000) if n % rows == 0 and n % per == 0 and n // per == rows - fewer)
