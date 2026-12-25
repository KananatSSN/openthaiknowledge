"""ข้อ 45 — white ≥ red and white + red ≥ 76 give white ≥ 38; yellow ≥ 3·white, so white + yellow ≥ 4·38 = 152.

76 is ``least`` and yellow is at least ``times`` white. ``check`` tries the numbers of balls."""
PARAMS = {'least': 76, 'times': 3}
ANSWER = 152
VARIANTS = [{'least': 75}, {'least': 11}, {'least': 20, 'times': 5}]


def solve(least, times):
    return (least + 1) // 2 * (1 + times)


def check(least, times):
    best = None
    for w in range(60):
        for r in range(w + 1):
            if w + r >= least:
                y = next(y for y in range(1000) if w * times <= y)
                best = w + y if best is None else min(best, w + y)
    return best
