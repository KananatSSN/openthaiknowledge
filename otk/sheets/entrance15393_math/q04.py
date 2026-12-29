"""ข้อ 4 — Nobody takes both: (N − M) + (N − F) = 32 and F + M = 20, so N = 26 and 6 take neither.

``check`` tries every split."""
PARAMS = {'either': 20}
ANSWER = 6
VARIANTS = [{'either': 22}]


def solve(either=20):
    return (17 + 15 - either) // 2


def check(either=20):
    return next(n for n in range(100) for f in range(either + 1) if f + n == 17 and (either - f) + n == 15)
