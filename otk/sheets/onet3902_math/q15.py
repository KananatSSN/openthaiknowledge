"""ข้อ 15 — 18 of 60 are 30 %, so 100 − 30 − 10 = 60.

``check`` counts the sportsmen; f is the 18."""
PARAMS = {'f': 18}
ANSWER = 60
VARIANTS = [{'f': 12}]


def solve(f=18):
    return 90 - f * 100 // 60


def check(f=18):
    run = 60 * 10 // 100
    return (60 - f - run) * 100 // 60
