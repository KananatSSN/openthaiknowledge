"""ข้อ 10 — 1775 ÷ 355.

``check`` lets the sound run second by second; d is the distance in metres."""
PARAMS = {'d': 1775}
ANSWER = 5
VARIANTS = [{'d': 1420}]


def solve(d=1775):
    return d // 355


def check(d=1775):
    t = way = 0
    while way < d:
        way += 355
        t += 1
    return t

