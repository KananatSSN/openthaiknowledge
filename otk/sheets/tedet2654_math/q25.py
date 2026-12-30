"""ข้อ 25 — Back from 43: 86 and 21, then 172 and 42, then 344 and 84.

``check`` tests all first numbers; r is the 43."""
PARAMS = {'r': 43}
ANSWER = 428
VARIANTS = [{'r': 23}]


def solve(r=43):
    rooms = {r}
    for _ in range(3):
        rooms = {2 * v for v in rooms} | {(v - 1) // 2 for v in rooms if v % 4 == 3}
    return sum(rooms)


def check(r=43):
    def after(v):
        for _ in range(3):
            v = 2 * v + 1 if v % 2 else v // 2
        return v
    return sum(v for v in range(1, 8 * r + 10) if after(v) == r)

