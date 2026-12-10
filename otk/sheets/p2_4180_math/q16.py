"""ข้อ 16 — 375 − 39 = 336 (option 1).

The answer is a − b. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 375, 'b': 39}
ANSWER = 336
VARIANTS = [{'b': 48}, {'a': 402}, {'a': 100, 'b': 1}]


def solve(a=375, b=39):
    return a - b


def check(a=375, b=39):
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
