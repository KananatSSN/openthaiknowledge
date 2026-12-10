"""ข้อ 13 — 423 − 410 = 13 (option 2).

The answer is a − b. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 423, 'b': 410}
ANSWER = 13
VARIANTS = [{'b': 399}, {'a': 500}, {'a': 301, 'b': 299}]


def solve(a=423, b=410):
    return a - b


def check(a=423, b=410):
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
