"""ข้อ 17 — the girls' bars read 22 + 33 + 27 + 14 = 96 (option 1).

The answer is the total of the girls' bars. ``check`` adds them one at a time."""

PARAMS = {'girls': [22, 33, 27, 14]}
ANSWER = 96
VARIANTS = [{'girls': [25, 33, 27, 14]}, {'girls': [10, 20, 30, 40]}, {'girls': [18, 41, 9, 26]}]


def solve(girls=[22, 33, 27, 14]):
    return sum(girls)


def check(girls=[22, 33, 27, 14]):
    t = 0
    for g in girls:
        t += g
    return t
