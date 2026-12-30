"""ข้อ 9 — A = 10 and B = 1,000.

``check`` counts; n is the 999,990."""
PARAMS = {'n': 999990}
ANSWER = 990
VARIANTS = [{'n': 999900}]


def solve(n=999990):
    return 10 ** 6 // 1000 - (10 ** 6 - n)


def check(n=999990):
    a = len(range(n, 10 ** 6))
    b = len(range(0, 10 ** 6, 1000))
    return max(a, b) - min(a, b)

