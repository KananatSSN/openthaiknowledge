"""ข้อ 25 — 13 + 43 + 30.

``check`` tries the numbers; d is the 30."""
PARAMS = {'d': 30}
ANSWER = 86
VARIANTS = [{'d': 25}]


def solve(d=30):
    return 13 + (13 + d) + d


def check(d=30):
    found = {larry + sarah + abs(sarah - larry) for larry in range(12, 15) for sarah in range(100) if larry % 2 and sarah - larry == d}
    return found.pop() if len(found) == 1 else None

