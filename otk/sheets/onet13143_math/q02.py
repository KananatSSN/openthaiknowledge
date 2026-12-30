"""ข้อ 2 — 2085300 − 642600 − 178600 = 1264100 millions = 1.2641 · 10¹². The answer is the pair (1.2641, 12).

``check`` works in baht and counts the digits; c is the 178600."""
PARAMS = {'c': 178600}
ANSWER = (1.2641, 12)
TOL = 1e-09
VARIANTS = [{'c': 78600}]


def solve(c=178600):
    v = (2085300 - 642600 - c) * 10 ** 6
    e = len(str(v)) - 1
    return (v / 10 ** e, e)


def check(c=178600):
    v, e = 2085300 * 10 ** 6 - 642600 * 10 ** 6 - c * 10 ** 6, 0
    while v % 10 == 0:
        v, e = v // 10, e + 1
    return (float(str(v)[0] + '.' + str(v)[1:]), e + len(str(v)) - 1)

