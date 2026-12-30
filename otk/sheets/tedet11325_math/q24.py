"""ข้อ 24 — 2.6 : 0.2 = 13 doublings. The answer is the option number.

``check`` goes up in steps of 0.2; o lists the options."""
PARAMS = {'o': (26, 512, 1024, 4096, 8192)}
ANSWER = 5
VARIANTS = [{'o': (26, 512, 8192, 4096, 1024)}]


def solve(o=(26, 512, 1024, 4096, 8192)):
    return o.index(2 ** ((90 - 64) // 2)) + 1


def check(o=(26, 512, 1024, 4096, 8192)):
    level, times = 64, 1
    while level < 90:
        level += 2
        times *= 2
    return next(k for k, v in enumerate(o, 1) if v == times)

