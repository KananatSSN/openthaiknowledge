"""ข้อ 2 — 86 is too small, 96 is enough.

``check`` tries the digits; a is the 87."""
PARAMS = {'a': 87}
ANSWER = 9
VARIANTS = [{'a': 78}]


def solve(a=87):
    return next(d for d in range(1, 10) if 10 * d + 6 > a and 10 * d - 4 <= a)


def check(a=87):
    ok = [d for d in range(1, 10) if a < int(str(d) + '6')]
    return min(ok)

