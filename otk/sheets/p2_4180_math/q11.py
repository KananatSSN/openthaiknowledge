"""ข้อ 11 — 754 − 632 = 122 (option 1).

The answer is a − b. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 754, 'b': 632}
ANSWER = 122
VARIANTS = [{'b': 589}, {'a': 800}, {'a': 403, 'b': 128}]


def solve(a=754, b=632):
    return a - b


def check(a=754, b=632):
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
