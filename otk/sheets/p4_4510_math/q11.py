"""ข้อ 11 — 2,449 ÷ 79 = 31 rooms a floor (option 3). The answer is the value of that number sentence. ``check`` does long division."""

PARAMS = {'a': 2449, 'b': 79}
ANSWER = 31
VARIANTS = [{'a': 2528}, {'b': 31}, {'a': 1350, 'b': 45}]


def solve(a=2449, b=79):
    q, r = divmod(a, b)
    return q if r == 0 else None


def check(a=2449, b=79):
    # long division digit by digit
    q, r = 0, 0
    for d in str(a):
        r = r * 10 + int(d)
        q = q * 10 + r // b
        r %= b
    return q if r == 0 else None
