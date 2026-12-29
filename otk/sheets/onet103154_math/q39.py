"""ข้อ 39 — 10 of the 15 + 10 + 25 = 50 free rooms are on the second floor: 1/5.

``check`` numbers the rooms."""
PARAMS = {'rooms': (15, 10, 25), 'floor': 2}
ANSWER = 0.2
VARIANTS = [{'floor': 3}, {'rooms': (12, 18, 30)}]


def solve(rooms=(15, 10, 25), floor=2):
    return rooms[floor - 1] / sum(rooms)


def check(rooms=(15, 10, 25), floor=2):
    every = [f for f, n in enumerate(rooms, 1) for _ in range(n)]
    return every.count(floor) / len(every)
