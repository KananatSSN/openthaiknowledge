"""ข้อ 22 — 152.3 − 68.8. The answer is the option number.

``check`` places the five towns on a line; o lists the options in tenths."""
PARAMS = {'o': (723, 788, 835, 885, 1211)}
ANSWER = 3
VARIANTS = [{'o': (835, 788, 723, 885, 1211)}]


def solve(o=(723, 788, 835, 885, 1211)):
    return o.index(1523 - 688) + 1


def check(o=(723, 788, 835, 885, 1211)):
    E = 1523
    D = E - 326
    C = E - 688
    B = C - 523
    assert D == 1197 and 0 < B < C < D
    return next(k for k, v in enumerate(o, 1) if v == C)

