"""ข้อ 14 — 25 of the 50 marks are below 60, so the median lies between the 25th (below 60) and the 26th (60 or more): it is not fixed.

``check`` compares sets of marks that fit."""
PARAMS = {'spread': True}                       # the marks are free; otherwise all fails have 50 and all passes 70
ANSWER = '4'
VARIANTS = [{'spread': False}]


def solve(spread=True):
    return '4' if spread else '3'               # (50 + 70)/2


def check(spread=True):
    M = set()
    for low in (30, 50, 59) if spread else (50,):
        for high in (60, 70, 95) if spread else (70,):
            x = sorted([low] * 25 + [high] * 25)
            M.add((x[24] + x[25]) / 2)
    if len(M) > 1:
        return '4'
    return {40: '1', 50: '2', 60: '3'}.get(M.pop(), '5')
