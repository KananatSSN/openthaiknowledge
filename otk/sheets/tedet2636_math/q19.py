"""ข้อ 19 — The number is 13.

``check`` tries the numbers; w is the wrong result 45."""
PARAMS = {'w': 45}
ANSWER = 19
VARIANTS = [{'w': 51}]


def solve(w=45):
    return 32 - (w - 32)


def check(w=45):
    return next(32 - v for v in range(33) if v + 32 == w)

