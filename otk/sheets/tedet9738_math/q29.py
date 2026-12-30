"""ข้อ 29 — 2 · 3 · 7 · 1.22 = 51.24. The answer is the option number.

``check`` compares the lengths of both lanes; o is in centimetres."""
PARAMS = {'o': [3660, 4392, 5124, 5856, 6225]}
ANSWER = 3
VARIANTS = [{'o': [4392, 5124, 5856, 6225, 3660]}]


def solve(o=[3660, 4392, 5124, 5856, 6225]):
    return o.index(2 * 3 * 7 * 122) + 1


def check(o=[3660, 4392, 5124, 5856, 6225]):
    # the inner bends are 2 · 120 m = 3 · diameter
    inner = 24000 // 3
    outer = inner + 2 * 7 * 122
    return next(k for k, x in enumerate(o, 1) if 16000 + 24000 + x == 16000 + 3 * outer)

