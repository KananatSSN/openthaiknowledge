"""ข้อ 3 — swimming every day from 2 to 22 July, counting both ends, is 21 days = 3 weeks (option 2).

The answer is the number of weeks in the days from d1 to d2 inclusive. ``check`` crosses off days one at a time."""

PARAMS = {'d1': 2, 'd2': 22}
ANSWER = 3
VARIANTS = [{'d2': 29}, {'d1': 9}, {'d1': 1, 'd2': 14}]


def solve(d1=2, d2=22):
    q, r = divmod(d2 - d1 + 1, 7)
    return q if r == 0 else (d2 - d1 + 1) / 7


def check(d1=2, d2=22):
    days = sum(1 for _ in range(d1, d2 + 1))
    w = 0
    while days >= 7:
        days -= 7
        w += 1
    return w if days == 0 else None
