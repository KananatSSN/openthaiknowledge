"""ข้อ 4 — Vietnam, then Thailand. The answer is the option number.

``check`` counts the larger ones; o lists the numbers."""
PARAMS = {'o': [70078198, 7481026, 17168635, 98953535, 33181079]}
ANSWER = 1
VARIANTS = [{'o': [7481026, 17168635, 98953535, 33181079, 70078198]}]


def solve(o=[70078198, 7481026, 17168635, 98953535, 33181079]):
    return o.index(sorted(o)[-2]) + 1


def check(o=[70078198, 7481026, 17168635, 98953535, 33181079]):
    return next(k for k, x in enumerate(o, 1) if sum(y > x for y in o) == 1)

