"""ข้อ 10 — 4,725 ÷ 15 = 315 bags (option 4). The answer is the value of that number sentence. ``check`` does long division."""

PARAMS = {'a': 4725, 'b': 15}
ANSWER = 315
VARIANTS = [{'b': 25}, {'a': 5250}, {'a': 1080, 'b': 12}]


def solve(a=4725, b=15):
    q, r = divmod(a, b)
    return q if r == 0 else None


def check(a=4725, b=15):
    # long division digit by digit
    q, r = 0, 0
    for d in str(a):
        r = r * 10 + int(d)
        q = q * 10 + r // b
        r %= b
    return q if r == 0 else None
