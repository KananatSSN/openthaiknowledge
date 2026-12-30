"""ข้อ 1 — a = 3, b = 10, c = 1, d = 2 and e = 7. The answer is the option number.

``check`` carries out the steps on both sides; v lists the printed values."""
PARAMS = {'v': (3, 10, -1, 2, 7)}
ANSWER = 3
VARIANTS = [{'v': (3, 10, 1, 2, 6)}]


def solve(v=(3, 10, -1, 2, 7)):
    return next(k for k in range(5) if v[k] != (3, 10, 1, 2, 7)[k]) + 1


def check(v=(3, 10, -1, 2, 7)):
    a, b, c, d, e = v
    ok = (-3 + a == 0, 7 + a == b if -3 + a == 0 else True, 1 - c == 0 and 15 - c == 14, 2 % d == 0 and 2 // d == 1, 2 * e + 1 == 15)
    return ok.index(False) + 1 if ok.count(False) == 1 else None

