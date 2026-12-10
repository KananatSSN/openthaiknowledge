"""ข้อ 18 — 827 − 695 = 132 (option 3).

The answer is a − b. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 827, 'b': 695}
ANSWER = 132
VARIANTS = [{'b': 698}, {'a': 900}, {'a': 510, 'b': 256}]


def solve(a=827, b=695):
    return a - b


def check(a=827, b=695):
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
