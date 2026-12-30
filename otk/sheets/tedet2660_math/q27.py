"""ข้อ 27 — 3 to the 6 is 729 and 3 to the 7 is 2,187.

``check`` folds until there are enough; m is the 730 layers."""
PARAMS = {'m': 730}
ANSWER = 7
VARIANTS = [{'m': 700}]


def solve(m=730):
    return next(n for n in range(20) if 3 ** n > m)


def check(m=730):
    layers, times = 1, 0
    while layers <= m:
        layers += layers + layers
        times += 1
    return times

