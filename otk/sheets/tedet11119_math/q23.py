"""ข้อ 23 — 18 cm at 2 cm in ten minutes. The answer is the option number.

``check`` burns the candle step by step; o lists the times in minutes."""
PARAMS = {'o': [70, 90, 110, 130, 150]}
ANSWER = 2
VARIANTS = [{'o': [90, 110, 130, 150, 70]}]


def solve(o=[70, 90, 110, 130, 150]):
    return o.index((25 - 7) // (25 - 23) * 10) + 1


def check(o=[70, 90, 110, 130, 150]):
    t, length = 0, 25
    while length > 7:
        t, length = t + 10, length - 2
    return next(k for k, x in enumerate(o, 1) if x == t)

