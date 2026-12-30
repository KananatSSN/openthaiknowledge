"""ข้อ 9 — 964 − 770.

``check`` tries the amounts; s is the sum 964."""
PARAMS = {'s': 964}
ANSWER = 194
VARIANTS = [{'s': 950}]


def solve(s=964):
    return s - (190 + 170 + 210 + 200)


def check(s=964):
    return next(c for c in range(1000) if 190 + 170 + c + 210 + 200 == s)

