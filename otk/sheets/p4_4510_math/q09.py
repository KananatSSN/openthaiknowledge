"""ข้อ 9 — 30 × 199 = 5,970 baht (option 4). The answer is the value of that number sentence. ``check`` does long multiplication."""

PARAMS = {'a': 30, 'b': 199}
ANSWER = 5970
VARIANTS = [{'a': 25}, {'b': 249}, {'a': 48, 'b': 125}]


def solve(a=30, b=199):
    return a * b


def check(a=30, b=199):
    # long multiplication, one digit of b at a time
    out, place = 0, 1
    while b:
        out += a * (b % 10) * place
        b, place = b // 10, place * 10
    return out
