"""ข้อ 15 — 54 legs belong to the ladybirds.

``check`` tries the numbers; t is the 102."""
PARAMS = {'t': 102}
ANSWER = 9
VARIANTS = [{'t': 90}]


def solve(t=102):
    return (t - 6 * 8) // 6


def check(t=102):
    return next(n for n in range(100) if 6 * 8 + 6 * n == t)

