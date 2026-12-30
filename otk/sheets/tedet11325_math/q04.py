"""ข้อ 4 — Half the width needs twice the length.

``check`` tries the lengths; n is the 20 cm."""
PARAMS = {'n': 20}
ANSWER = 20
VARIANTS = [{'n': 26}]


def solve(n=20):
    return 2 * n - n


def check(n=20):
    return next(k for k in range(1, 1000) if 6 * (n + k) * 10 == 12 * n * 10)

