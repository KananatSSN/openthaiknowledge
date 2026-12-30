"""ข้อ 4 — 55, 43 and 65 minutes.

``check`` lets a clock run from stage to stage; m is the time to the temple."""
PARAMS = {'m': 55}
ANSWER = 163
VARIANTS = [{'m': 50}]


def solve(m=55):
    return m + 43 + 60 + 5


def check(m=55):
    h, a = 0, 0
    for x, y in ((0, m), (0, 43), (1, 5)):
        h, a = h + x + (a + y) // 60, (a + y) % 60
    return 60 * h + a

