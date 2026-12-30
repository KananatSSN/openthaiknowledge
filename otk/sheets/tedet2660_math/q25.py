"""ข้อ 25 — R sits on 35 at the right end, D on 42 − 1.

``check`` draws the seats; w is the 7 seats of a row."""
PARAMS = {'w': 7}
ANSWER = 41
VARIANTS = [{'w': 8}]


def solve(w=7):
    seat = next(v for v in range(30, 40) if v % w == 0)
    return seat + w - 1


def check(w=7):
    seats = [list(range(w * r + 1, w * r + w + 1)) for r in range(12)]
    found = set()
    for front, back in zip(seats, seats[1:]):
        for c in (0, w - 1):
            if front[c] // 10 == 3 and c - 1 >= 0:
                found.add(back[c - 1])
    return found.pop() if len(found) == 1 else None

