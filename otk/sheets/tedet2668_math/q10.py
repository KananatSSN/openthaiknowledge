"""ข้อ 10 — Daisy 800 and Luna 140 baht.

``check`` lays out all notes; m lists the notes of 500, 100, 50 and 20 baht."""
PARAMS = {'m': ((0, 4, 0, 0), (1, 3, 0, 0), (0, 3, 1, 0), (0, 0, 2, 2), (1, 1, 2, 2), (1, 2, 1, 2))}
ANSWER = 660
VARIANTS = [{'m': ((0, 4, 0, 0), (1, 3, 0, 0), (0, 3, 1, 0), (0, 2, 2, 2), (1, 1, 2, 2), (1, 2, 1, 2))}]


def solve(m=((0, 4, 0, 0), (1, 3, 0, 0), (0, 3, 1, 0), (0, 0, 2, 2), (1, 1, 2, 2), (1, 2, 1, 2))):
    money = [500 * a + 100 * b + 50 * c + 20 * d for a, b, c, d in m]
    return max(money) - min(money)


def check(m=((0, 4, 0, 0), (1, 3, 0, 0), (0, 3, 1, 0), (0, 0, 2, 2), (1, 1, 2, 2), (1, 2, 1, 2))):
    money = []
    for row in m:
        notes = [500] * row[0] + [100] * row[1] + [50] * row[2] + [20] * row[3]
        total = 0
        for v in notes:
            total += v
        money.append(total)
    money.sort()
    return money[-1] - money[0]

