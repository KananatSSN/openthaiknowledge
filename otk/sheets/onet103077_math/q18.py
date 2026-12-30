"""ข้อ 18 — 21 + 67 + 50 = 138.

``check`` goes from one to the next; m is the 21."""
PARAMS = {'m': 21}
ANSWER = 138
VARIANTS = [{'m': 30}]


def solve(m=21):
    return 3 * m + 75


def check(m=21):
    ruby = m + 46
    jade = ruby - 17
    return m + ruby + jade

