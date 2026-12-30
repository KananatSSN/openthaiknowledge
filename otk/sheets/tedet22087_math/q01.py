"""ข้อ 1 — 1.217 · 100 = 121.7.

``check`` multiplies in thousandths until it fits; a is 1000 times the first number."""
PARAMS = {'a': 121700}
ANSWER = 100
VARIANTS = [{'a': 12170}]


def solve(a=121700):
    return a // 1217


def check(a=121700):
    return next(k for k in range(1, 9999) if 1217 * k == a)

