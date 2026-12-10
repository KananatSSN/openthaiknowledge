"""ข้อ 8 — 21/8 = 2 5/8 (option 2).

The answer is (whole, numerator, denominator). ``check`` takes out the denominator as often as it fits."""

PARAMS = {'a': 21, 'b': 8}
ANSWER = (2, 5, 8)
VARIANTS = [{'a': 29}, {'b': 6}, {'a': 47, 'b': 9}]


def solve(a=21, b=8):
    w, r = divmod(a, b)
    return (w, r, b)


def check(a=21, b=8):
    w = 0
    while a >= b:
        a -= b
        w += 1
    return (w, a, b)
