"""ข้อ 18 — 17, 21, 18 and 18. The answer is the option number.

``check`` tests every chart against the text; o lists the bars."""
PARAMS = {'o': [(18, 21, 17, 17), (18, 21, 18, 17), (17, 21, 16, 16), (17, 21, 18, 18), (16, 21, 17, 17)]}
ANSWER = 4
VARIANTS = [{'o': [(18, 21, 18, 17), (17, 21, 16, 16), (17, 21, 18, 18), (16, 21, 17, 17), (18, 21, 17, 17)]}]


def solve(o=[(18, 21, 17, 17), (18, 21, 18, 17), (17, 21, 16, 16), (17, 21, 18, 18), (16, 21, 17, 17)]):
    rest = 74 - 21 - (21 - 4)
    return [tuple(x) for x in o].index((17, 21, rest // 2, rest // 2)) + 1


def check(o=[(18, 21, 17, 17), (18, 21, 18, 17), (17, 21, 16, 16), (17, 21, 18, 18), (16, 21, 17, 17)]):
    return next(k for k, (p, b, l1, s) in enumerate(o, 1) if p + b + l1 + s == 74 and b == 21 and b - p == 4 and l1 == s)

