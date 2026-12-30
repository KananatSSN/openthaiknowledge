"""ข้อ 9 — 17 pipes reach 85 m only.

``check`` lays pipe after pipe; n is the length."""
PARAMS = {'n': 88}
ANSWER = 18
VARIANTS = [{'n': 95}]


def solve(n=88):
    return -(-n // 5)


def check(n=88):
    pipes = 0
    while 5 * pipes < n:
        pipes += 1
    return pipes

