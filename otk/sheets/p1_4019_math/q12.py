"""ข้อ 12 — 72 − 46 = 26 (option 2).

The answer is a − b. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 72, 'b': 46}
ANSWER = 26
VARIANTS = [{'b': 39}, {'a': 90}, {'a': 64, 'b': 18}]


def solve(a=72, b=46):
    return a - b


def check(a=72, b=46):
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
