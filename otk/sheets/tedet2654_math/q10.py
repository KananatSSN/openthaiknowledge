"""ข้อ 10 — Add 8, three times, less 12.

``check`` runs the program for all numbers; r is the 81."""
PARAMS = {'r': 81}
ANSWER = 23
VARIANTS = [{'r': 99}]


def solve(r=81):
    return (r + 12) // 3 - 8


def check(r=81):
    def program(v):
        return (v + 8) * 3 - 12
    assert program(8) == 36 and program(14) == 54
    return next(v for v in range(1, 500) if program(v) == r)

