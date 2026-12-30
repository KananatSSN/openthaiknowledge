"""ข้อ 6 — (15 − 3) ÷ 2.

``check`` tries the ages; s is the 15."""
PARAMS = {'s': 15}
ANSWER = 6
VARIANTS = [{'s': 21}]


def solve(s=15):
    return (s - 3) // 2


def check(s=15):
    return next(v for v in range(s) if v + v + 3 == s)

