"""ข้อ 24 — 880 people paid: 80a + 50(880 − a) = 62000 gives a = 600, so 400 children came.

``check`` tries the numbers of adults; s is the 62000."""
PARAMS = {'s': 62000}
ANSWER = 400
VARIANTS = [{'s': 59000}]


def solve(s=62000):
    return 1000 - (s - 50 * 880) // 30


def check(s=62000):
    return next(1000 - a for a in range(881) if 80 * a + 50 * (1000 - a - 120) == s)

