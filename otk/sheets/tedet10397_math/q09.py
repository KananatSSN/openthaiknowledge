"""ข้อ 9 — Steve needs 4 minutes.

``check`` folds during an hour; t lists the times."""
PARAMS = {'t': (7, 5, 6, 4)}
ANSWER = 15
VARIANTS = [{'t': (7, 5, 6, 8)}]


def solve(t=(7, 5, 6, 4)):
    return max(60 // x for x in t)


def check(t=(7, 5, 6, 4)):
    best = 0
    for x in t:
        birds = 0
        while (birds + 1) * x <= 60:
            birds += 1
        best = max(best, birds)
    return best

