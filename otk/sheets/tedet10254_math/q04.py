"""ข้อ 4 — 80 + 30.

``check`` sorts the numbers; f lists the fruit."""
PARAMS = {'f': (70, 50, 60, 80, 30)}
ANSWER = 110
VARIANTS = [{'f': (70, 50, 60, 90, 30)}]


def solve(f=(70, 50, 60, 80, 30)):
    return max(f) + min(f)


def check(f=(70, 50, 60, 80, 30)):
    row = sorted(f)
    return row[0] + row[-1]

