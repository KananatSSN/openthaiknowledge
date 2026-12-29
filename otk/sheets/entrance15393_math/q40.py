"""ข้อ 40 — The standard scores add to 0, so the last is −2.5: 60 − 25.

``check`` uses the sum of the marks."""
PARAMS = {'s': 2.5}
ANSWER = 35
VARIANTS = [{'s': -1}]


def solve(s=2.5):
    return 60 - 10 * s


def check(s=2.5):
    return 20 * 60 - (19 * 60 + 10 * s)
