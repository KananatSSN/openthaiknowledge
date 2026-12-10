"""ข้อ 13 — 5,600 ÷ 25 = 224 boxes (option 2). The answer is the value of that number sentence. ``check`` does long division."""

PARAMS = {'a': 5600, 'b': 25}
ANSWER = 224
VARIANTS = [{'b': 20}, {'a': 6250}, {'a': 4800, 'b': 32}]


def solve(a=5600, b=25):
    q, r = divmod(a, b)
    return q if r == 0 else None


def check(a=5600, b=25):
    # long division digit by digit
    q, r = 0, 0
    for d in str(a):
        r = r * 10 + int(d)
        q = q * 10 + r // b
        r %= b
    return q if r == 0 else None
