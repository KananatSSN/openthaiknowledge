"""ข้อ 2 — 1,040 million more. The answer is the option number.

``check`` goes year by year; o is in millions."""
PARAMS = {'o': [7804, 8064, 8264, 8304, 8504]}
ANSWER = 5
VARIANTS = [{'o': [8064, 8264, 8304, 8504, 7804]}]


def solve(o=[7804, 8064, 8264, 8304, 8504]):
    return o.index(7464 + 13 * 80) + 1


def check(o=[7804, 8064, 8264, 8304, 8504]):
    n = 7464
    for year in range(2017, 2030):
        n += 80
    return next(k for k, x in enumerate(o, 1) if x == n)

