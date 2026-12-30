"""ข้อ 4 — 1,081 − 1,043. The answer is the option number.

``check`` compares boys and girls apart; o lists the lead of the blue team."""
PARAMS = {'o': [42, 38, 32, -42, -38]}
ANSWER = 2
VARIANTS = [{'o': [38, 32, -42, -38, 42]}]


def solve(o=[42, 38, 32, -42, -38]):
    return o.index(696 + 385 - 624 - 419) + 1


def check(o=[42, 38, 32, -42, -38]):
    boys, girls = 696 - 624, 419 - 385
    return next(k for k, x in enumerate(o, 1) if x + girls == boys)

