"""ข้อ 7 — 56,355 × 7 = 394,485 baht (option 2). The answer is the value of that number sentence. ``check`` does long multiplication."""

PARAMS = {'a': 56355, 'b': 7}
ANSWER = 394485
VARIANTS = [{'b': 9}, {'a': 48210}, {'a': 1234, 'b': 56}]


def solve(a=56355, b=7):
    return a * b


def check(a=56355, b=7):
    # long multiplication, one digit of b at a time
    out, place = 0, 1
    while b:
        out += a * (b % 10) * place
        b, place = b // 10, place * 10
    return out
