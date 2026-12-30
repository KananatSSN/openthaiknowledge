"""ข้อ 16 — The tens digit can be 0, 1, 2, 3 or 4.

``check`` tests all numbers between; t is the 854."""
PARAMS = {'t': 854}
ANSWER = 10
VARIANTS = [{'t': 874}]


def solve(t=854):
    return sum(d for d in range(10) if 431 < 805 + 10 * d < t)


def check(t=854):
    return sum(v // 10 % 10 for v in range(432, t) if str(v)[0] == '8' and str(v)[2] == '5')

