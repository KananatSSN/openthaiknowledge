"""ข้อ 27 — 65 + 24 + 85 − 100.

``check`` scores by the number of digits; d lists the darts."""
PARAMS = {'d': (40, 4, 60, 100)}
ANSWER = 74
VARIANTS = [{'d': (40, 8, 60, 100)}]


def solve(d=(40, 4, 60, 100)):
    return sum(6 * v if v < 10 else v + 25 if v < 100 else -v for v in d)


def check(d=(40, 4, 60, 100)):
    score = {1: lambda v: v * 6, 2: lambda v: v + 25, 3: lambda v: 0 - v}
    total = 0
    for v in d:
        total += score[len(str(v))](v)
    return total

