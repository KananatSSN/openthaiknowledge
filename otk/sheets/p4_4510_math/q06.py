"""ข้อ 6 — 19,900 × 9 = 179,100 baht (option 2). The answer is the value of that number sentence. ``check`` does long multiplication."""

PARAMS = {'a': 19900, 'b': 9}
ANSWER = 179100
VARIANTS = [{'b': 7}, {'a': 25500}, {'a': 8450, 'b': 12}]


def solve(a=19900, b=9):
    return a * b


def check(a=19900, b=9):
    # long multiplication, one digit of b at a time
    out, place = 0, 1
    while b:
        out += a * (b % 10) * place
        b, place = b // 10, place * 10
    return out
