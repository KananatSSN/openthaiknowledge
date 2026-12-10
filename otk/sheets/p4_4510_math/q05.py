"""ข้อ 5 — 876,950 − 649,965 = 226,985 baht short (option 4). The answer is the value of that number sentence. ``check`` subtracts column by column with borrowing."""

PARAMS = {'a': 876950, 'b': 649965}
ANSWER = 226985
VARIANTS = [{'b': 649569}, {'a': 900000}, {'a': 405120, 'b': 98765}]


def solve(a=876950, b=649965):
    return a - b


def check(a=876950, b=649965):
    # column subtraction with borrowing
    out, borrow, place = 0, 0, 1
    while a or b:
        d = a % 10 - b % 10 - borrow
        borrow = 1 if d < 0 else 0
        out += (d + 10 * borrow) * place
        a, b, place = a // 10, b // 10, place * 10
    return out
