"""ข้อ 8 — a = 15 − 12 = 3, b is the mean 8 and c the median 8.

Any c from 7 to 9 gives the least sum of distances; the median is meant.
``check`` scans for b and takes the middle of all the best c."""
PARAMS = {'range': 12}
ANSWER = 19
VARIANTS = [{'range': 11.5}, {'range': 14}]
_REST = (5, 6, 7, 10, 15, 5, 10, 10, 9)


def solve(range=12):
    data = sorted((*_REST, 15 - range))
    return data[0] + sum(data) / 10 + (data[4] + data[5]) / 2


def check(range=12):
    a = 15 - range
    data = (*_REST, a)
    grid = []
    t = 0
    while t <= 400:
        grid.append(t / 20)
        t += 1
    b = min(grid, key=lambda v: sum((x - v) ** 2 for x in data))
    dist = {v: round(sum(abs(x - v) for x in data), 9) for v in grid}
    best = [v for v in grid if dist[v] == min(dist.values())]
    return a + b + (best[0] + best[-1]) / 2
