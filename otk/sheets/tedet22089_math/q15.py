"""ข้อ 15 — All ways pass the three free crossings beside the pond.

``check`` walks backwards from the library; w lists the two building sites."""
from itertools import combinations

PARAMS = {'w': ((4, 2), (5, 1))}
ANSWER = 100
VARIANTS = [{'w': ((4, 2), (5, 4))}]


def solve(w=((4, 2), (5, 1))):
    shut = {(x, y) for x in range(3) for y in (3, 4)} | set(w)
    ways = {}
    for y in range(7):
        for x in range(6):
            ways[x, y] = 0 if (x, y) in shut else 1 if x == y == 0 else ways.get((x - 1, y), 0) + ways.get((x, y - 1), 0)
    return ways[5, 6]


def check(w=((4, 2), (5, 1))):
    shut = {(x, y) for x in range(3) for y in (3, 4)} | set(w)
    total = 0
    for right in combinations(range(11), 5):
        x = y = 0
        free = True
        for k in range(11):
            x, y = (x + 1, y) if k in right else (x, y + 1)
            free = free and (x, y) not in shut
        total += free
    return total

