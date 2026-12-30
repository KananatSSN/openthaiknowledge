"""ข้อ 28 — 36 minutes.

``check`` goes through the shortest routes backwards from the end; j is the time for a traffic jam."""
from itertools import product

PARAMS = {'j': 10}
ANSWER = 21
VARIANTS = [{'j': 6}]


def solve(j=10):
    road = {}
    for x, y in product(range(6), repeat=2):
        for z in ((x + 1, y), (x, y + 1)):
            if max(z) < 6:
                road[((x, y), z)] = road[(z, (x, y))] = 3
    for p, q in (((0, 0), (0, 1)), ((1, 0), (2, 0)), ((2, 4), (3, 4))):
        road[(p, q)] = road[(q, p)] = 6
    for p, q in (((1, 0), (1, 1)), ((0, 2), (0, 3)), ((3, 1), (4, 1)), ((2, 3), (3, 3)), ((4, 4), (4, 5))):
        road[(p, q)] = road[(q, p)] = j
    for closed in (((3, 0), (4, 0)), ((1, 3), (2, 3)), ((2, 5), (3, 5)), ((3, 4), (3, 5)), ((5, 3), (5, 4))):
        del road[closed]
    best, ways = {(0, 0): 0}, {(0, 0): 1}
    todo = {(0, 0)}
    while todo:
        p = min(todo, key=lambda v: best[v])
        todo.remove(p)
        for (a, b), t in road.items():
            if a == p and best[p] + t <= best.get(b, 999):
                if best[p] + t < best.get(b, 999):
                    best[b], ways[b] = best[p] + t, 0
                    todo.add(b)
                ways[b] += ways[p]
    return ways[(4, 5)]


def check(j=10):
    # minutes to the right and to the left (rows 0 to 5), up and down (columns 0 to 5)
    right = [[3, 6, 3, 0, 3], [3, 3, 3, j, 3], [3] * 5, [3, 0, j, 3, 3], [3, 3, 6, 3, 3], [3, 3, 0, 3, 3]]
    left = [[3, 6, 3, 3, 3], [3, 3, 3, j, 3], [3] * 5, [3, 3, j, 3, 3], [3, 3, 6, 3, 3], [3] * 5]
    up = [[6, 3, j, 3, 3], [j, 3, 3, 3, 3], [3] * 5, [3, 3, 3, 3, 0], [3, 3, 3, 3, j], [3, 3, 3, 0, 3]]
    down = [[6, 3, j, 3, 3], [j, 3, 3, 3, 3], [3] * 5, [3] * 5, [3, 3, 3, 3, j], [3] * 5]
    # table[m][x][y]: routes from the start that take m minutes
    table = {0: {(0, 0): 1}}
    for m in range(1, 200):
        now = {}
        for x in range(6):
            for y in range(6):
                into = []
                if x > 0:
                    into.append((right[y][x - 1], (x - 1, y)))
                if x < 5:
                    into.append((left[y][x], (x + 1, y)))
                if y > 0:
                    into.append((up[x][y - 1], (x, y - 1)))
                if y < 5:
                    into.append((down[x][y], (x, y + 1)))
                now[(x, y)] = sum(table[m - t].get(p, 0) for t, p in into if 0 < t <= m)
        if now[(4, 5)]:
            return now[(4, 5)]
        table[m] = now

