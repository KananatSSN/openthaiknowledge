"""ข้อ 3 — 73,630 − 43,259 = 30,371 baht more (option 1). The answer is the value of that number sentence. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 73630, 'b': 43259}
ANSWER = 30371
VARIANTS = [{'b': 48259}, {'a': 80000}, {'a': 51204, 'b': 3987}]


def solve(a=73630, b=43259):
    return a - b


def check(a=73630, b=43259):
    # column subtraction with borrowing
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
