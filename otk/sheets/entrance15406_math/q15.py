"""ข้อ 15 — 20/(10/9 + 10/7) = 7.875, which is not listed.

``check`` adds the time of each metre."""
PARAMS = {'v': (9, 7)}
ANSWER = 7.875
VARIANTS = [{'v': (10, 6)}]


def solve(v=(9, 7)):
    return 2 * v[0] * v[1] / (v[0] + v[1])


def check(v=(9, 7)):
    t = sum(0.001 / (v[0] if m < 10000 else v[1]) for m in range(20000))
    return 20 / t
