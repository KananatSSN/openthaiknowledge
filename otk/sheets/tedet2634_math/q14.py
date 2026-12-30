"""ข้อ 14 — Half of the difference 8.

``check`` moves the oranges one by one; a is the 15."""
PARAMS = {'a': 15}
ANSWER = 4
VARIANTS = [{'a': 19}]


def solve(a=15):
    return (a - 7) // 2


def check(a=15):
    elder, younger, moved = a, 7, 0
    while elder > younger:
        elder, younger, moved = elder - 1, younger + 1, moved + 1
    return moved if elder == younger else None

