"""ข้อ 3 — 100,900,000 is the odd one out. The answer is the option number.

``check`` compares in ten-thousands; a is the number added in the third option."""
PARAMS = {'a': 1000000, 'b': 10000}
ANSWER = 3
VARIANTS = [{'a': 100000, 'b': 100000}]


def solve(a=1000000, b=10000):
    v = [99990000 + b, 10 ** 7 * 10, 99900000 + a, 10 ** 6 * 100, 90000000 + 10 ** 7]
    odd = [k for k, x in enumerate(v, 1) if v.count(x) == 1]
    return odd[0] if len(odd) == 1 else None


def check(a=1000000, b=10000):
    v = [9999 + b // 10000, 1000 * 10, 9990 + a // 10000, 100 * 100, 9000 + 1000]
    middle = sorted(v)[2]
    wrong = [k for k, x in enumerate(v, 1) if x != middle]
    return wrong[0] if len(wrong) == 1 else None

