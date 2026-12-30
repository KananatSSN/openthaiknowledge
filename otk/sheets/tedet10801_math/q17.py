"""ข้อ 17 — 224 + 103.

``check`` tries the length; a is the distance from Art to Jay."""
PARAMS = {'a': 103}
ANSWER = 327
VARIANTS = [{'a': 113}]


def solve(a=103):
    return 258 - 34 + a


def check(a=103):
    return next(j for j in range(1, 999) if j - a + 34 == 258)

