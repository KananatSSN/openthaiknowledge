"""ข้อ 20 — 13,600 and 14,000. The answer is the option number.

``check`` puts the options into the sum."""
PARAMS = {'o': [13200, 13400, 13600, 14000, 14400]}
ANSWER = 4
VARIANTS = [{'o': [13400, 13600, 14000, 14400, 13200]}]


def solve(o=[13200, 13400, 13600, 14000, 14400]):
    rest = 70800 - 14400 - 12800 - 16000
    return o.index((rest + 400) // 2) + 1


def check(o=[13200, 13400, 13600, 14000, 14400]):
    return next(k for k, x in enumerate(o, 1) if 14400 + 12800 + (x - 400) + x + 16000 == 70800)

