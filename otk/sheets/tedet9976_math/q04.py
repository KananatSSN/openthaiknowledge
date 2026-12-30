"""ข้อ 4 — From day 5 to day 6. The answer is the option number.

``check`` compares the changes; o is in tenths of a degree."""
PARAMS = {'o': [4, 7, 9, 10, 13]}
ANSWER = 4
VARIANTS = [{'o': [7, 9, 10, 13, 4]}]


def solve(o=[4, 7, 9, 10, 13]):
    t = [369, 378, 385, 375, 370, 366]
    return o.index(max(abs(a - b) for a, b in zip(t, t[1:]))) + 1


def check(o=[4, 7, 9, 10, 13]):
    t = (36.9, 37.8, 38.5, 37.5, 37.0, 36.6)
    best = 0
    for day in range(1, 6):
        change = round(10 * (t[day] - t[day - 1]))
        best = max(best, change, -change)
    return next(k for k, x in enumerate(o, 1) if x == best)

