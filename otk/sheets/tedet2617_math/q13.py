"""ข้อ 13 — 915 − 737.

``check`` compares dish by dish; f is the 675 of the fried rice."""
PARAMS = {'f': 675}
ANSWER = 178
VARIANTS = [{'f': 580}]


def solve(f=675):
    return abs((294 + 621) - (62 + f))


def check(f=675):
    return max(294 + 621, 62 + f) - min(294 + 621, 62 + f)

