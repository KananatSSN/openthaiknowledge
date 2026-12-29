"""ข้อ 16 — 1536 = 6·2⁸ is the ninth term: 6(2⁹ − 1).

``check`` adds the terms."""
PARAMS = {'last': 1536}
ANSWER = 4
VARIANTS = [{'last': 768}]
OPTIONS = (3 * 255, 3 * 511, 6 * 255, 6 * 511, 6 * 1023)


def solve(last=1536):
    return OPTIONS.index(2 * last - 6) + 1


def check(last=1536):
    total, t = 0, 6
    while t <= last:
        total, t = total + t, 2 * t
    return OPTIONS.index(total) + 1
