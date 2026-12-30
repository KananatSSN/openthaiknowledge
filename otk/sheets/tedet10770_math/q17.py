"""ข้อ 17 — 7.804 − 1.961 + 0.048. The answer is the option number.

``check`` starts from the options; o is in thousandths."""
PARAMS = {'o': [5795, 5843, 5885, 5891, 5363]}
ANSWER = 4
VARIANTS = [{'o': [5843, 5885, 5891, 5363, 5795]}]


def solve(o=[5795, 5843, 5885, 5891, 5363]):
    return o.index(7804 - 1961 + 48) + 1


def check(o=[5795, 5843, 5885, 5891, 5363]):
    return next(k for k, x in enumerate(o, 1) if x - 48 + 1961 == 7804)

