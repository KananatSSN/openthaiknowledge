"""ข้อ 22 — Over Dada, Haek, Express, Amwo, Sins and KH: 7 · 2 + 5 = 19.

``check`` tries all rides with at most two changes; c is the 5 minutes for a change."""
PARAMS = {'c': 5}
ANSWER = 619
VARIANTS = [{'c': 1}]


YELLOW = ('hall', 'park', 'theme', 'sun', 'hunt', 'ford', 'tap', 'yong', 'air', 'dada')
ORANGE = ('hall', 'uni', 'kh', 'sins', 'amwo', 'express', 'haek', 'dada')
PURPLE = ('jong', 'express', 'station', 'yong', 'ddc')


def solve(c=5):
    lines = (YELLOW, ORANGE, PURPLE)
    best = {}
    todo = [(0, -1, 'air', 0)]                 # minutes, stations passed, place, line
    while todo:
        todo.sort()
        t, n, at, k = todo.pop(0)
        if (at, k) in best:
            continue
        best[at, k] = (t, n)
        if at == 'uni':
            return 100 * n + t
        i = lines[k].index(at)
        todo += [(t + 2, n + 1, lines[k][j], k) for j in (i - 1, i + 1) if 0 <= j < len(lines[k])]
        todo += [(t + c, n, at, m) for m in range(3) if m != k and at in lines[m]]
    return None


def check(c=5):
    def stops(line, a, b):
        return abs(line.index(a) - line.index(b))
    rides = []
    for x in set(YELLOW) & set(ORANGE):
        rides.append((stops(YELLOW, 'air', x) + stops(ORANGE, x, 'uni'), 1))
    for x in set(YELLOW) & set(PURPLE):
        for y in set(PURPLE) & set(ORANGE):
            rides.append((stops(YELLOW, 'air', x) + stops(PURPLE, x, y) + stops(ORANGE, y, 'uni'), 2))
    time = {2 * n + c * m: n - 1 for n, m in rides}
    return 100 * time[min(time)] + min(time)

