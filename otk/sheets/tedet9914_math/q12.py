"""ข้อ 12 — 20 and 12 persons are missing; 1 + 9 + 12 = 22 reach the 20th place, so 80 + 100.

``check`` lists the persons; r is the 20th place."""
PARAMS = {'r': 20}
ANSWER = 180
VARIANTS = [{'r': 30}]


def solve(r=20):
    y = (50 - 18 + 4) // 3
    if r <= 1:
        return 260
    if r <= 10:
        return 220
    return 180 if r <= 10 + y else 140 if r <= 42 else 100


def check(r=20):
    y = next(y for y in range(33) if 8 + (2 * y - 4) + y + 9 + 1 == 50)
    room = [40] * 8 + [60] * (2 * y - 4) + [80] * y + [100] * 9 + [120]
    low = sorted(room, reverse=True)[r - 1]
    return low + low + 20

