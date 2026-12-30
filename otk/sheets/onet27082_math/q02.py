"""ข้อ 2 — 2085300 + 642600 + 104800 = 2832700 millions = 2.8327 · 10¹². The answer is the pair (2.8327, 12).

``check`` works in baht and counts the digits; c is the 104800."""
PARAMS = {'c': 104800}
ANSWER = (2.8327, 12)
TOL = 1e-09
VARIANTS = [{'c': 304800}]


def solve(c=104800):
    v = (2085300 + 642600 + c) * 10 ** 6
    e = len(str(v)) - 1
    return (v / 10 ** e, e)


def check(c=104800):
    v, e = sum(k * 10 ** 6 for k in (2085300, 642600, c)), 0
    while v % 10 == 0:
        v, e = v // 10, e + 1
    return (float(str(v)[0] + '.' + str(v)[1:]), e + len(str(v)) - 1)

