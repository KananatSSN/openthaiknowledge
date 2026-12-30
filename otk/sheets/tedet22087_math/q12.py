"""ข้อ 12 — 2.05 · 400 ml.

``check`` splits the way in kilometres and metres; m is the number of metres."""
PARAMS = {'m': 50}
ANSWER = 820
VARIANTS = [{'m': 75}]


def solve(m=50):
    return (2000 + m) * 400 // 1000


def check(m=50):
    return 400 + 400 + next(x for x in range(400) if 1000 * x == 400 * m)

