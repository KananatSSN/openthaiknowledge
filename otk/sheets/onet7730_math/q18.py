"""ข้อ 18 — 120a + 50(a + 360) = 162500 gives a = 850.

``check`` tries the numbers; s is the 162500."""
PARAMS = {'s': 162500}
ANSWER = 850
VARIANTS = [{'s': 145500}]


def solve(s=162500):
    return (s - 18000) // 170


def check(s=162500):
    return next(a for a in range(5000) if 120 * a + 50 * (a + 360) == s)

