"""ข้อ 13 — The triangles are similar with 2 : 4, so X = 1 and Y = 3.

``check`` tries the tenths; de is the 4."""
PARAMS = {'de': 4}
ANSWER = 4
TOL = 1e-09
VARIANTS = [{'de': 5}]


def solve(de=4):
    return 2 * 2 / de + 1.5 * de / 2


def check(de=4):
    x = next(k / 10 for k in range(1, 100) if k * de == 2 * 2 * 10)
    y = next(k / 100 for k in range(1, 2000) if 2 * k == 150 * de)
    return x + y

