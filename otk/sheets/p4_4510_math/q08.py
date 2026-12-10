"""ข้อ 8 — 379 × 38 = 14,402 pages (option 1). The answer is the value of that number sentence. ``check`` does long multiplication."""

PARAMS = {'a': 379, 'b': 38}
ANSWER = 14402
VARIANTS = [{'b': 45}, {'a': 412}, {'a': 256, 'b': 17}]


def solve(a=379, b=38):
    return a * b


def check(a=379, b=38):
    # long multiplication, one digit of b at a time
    out, place = 0, 1
    while b:
        out += a * (b % 10) * place
        b, place = b // 10, place * 10
    return out
