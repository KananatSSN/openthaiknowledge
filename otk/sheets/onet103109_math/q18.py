"""ข้อ 18 — The middle age is 69/3 = 23, so the eldest is 24.

``check`` tries the ages; s is the 69."""
PARAMS = {'s': 69}
ANSWER = 24
VARIANTS = [{'s': 48}]


def solve(s=69):
    return s // 3 + 1


def check(s=69):
    return next(a + 2 for a in range(s) if a + a + 1 + a + 2 == s)

