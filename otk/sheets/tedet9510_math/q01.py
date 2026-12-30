"""ข้อ 1 — 64 spokes for a bicycle. The answer is the option number.

``check`` divides the options; o lists them."""
PARAMS = {'o': [16560, 17560, 33120, 37120, 39120]}
ANSWER = 4
VARIANTS = [{'o': [17560, 33120, 37120, 39120, 16560]}]


def solve(o=[16560, 17560, 33120, 37120, 39120]):
    return o.index(580 * 2 * 32) + 1


def check(o=[16560, 17560, 33120, 37120, 39120]):
    return next(k for k, x in enumerate(o, 1) if x / 580 / 2 == 32)

