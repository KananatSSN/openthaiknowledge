"""ข้อ 12 — 1,512 ÷ 36 = 42 cans each (option 2). The answer is the value of that number sentence. ``check`` does long division."""

PARAMS = {'a': 1512, 'b': 36}
ANSWER = 42
VARIANTS = [{'b': 24}, {'a': 1800}, {'a': 945, 'b': 21}]


def solve(a=1512, b=36):
    q, r = divmod(a, b)
    return q if r == 0 else None


def check(a=1512, b=36):
    # long division digit by digit
    q, r = 0, 0
    for d in str(a):
        r = r * 10 + int(d)
        q = q * 10 + r // b
        r %= b
    return q if r == 0 else None
