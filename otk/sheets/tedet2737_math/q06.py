"""ข้อ 6 — The last score is 4 · 3 more than the first.

``check`` adds up the scores; f is the first score."""
PARAMS = {'f': 88}
ANSWER = 100
VARIANTS = [{'f': 80}]


def solve(f=88):
    return f + 4 * (92 - 89)


def check(f=88):
    middle = 4 * 89 - f
    return 4 * 92 - middle

