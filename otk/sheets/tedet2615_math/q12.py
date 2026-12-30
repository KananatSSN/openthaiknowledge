"""ข้อ 12 — 3 + 10 + 4.

``check`` puts all rulers on one scale; e is the end mark 6."""
PARAMS = {'e': 6}
ANSWER = 17
VARIANTS = [{'e': 8}]


def solve(e=6):
    return (4 - 1) + 10 + (e - 2)


def check(e=6):
    # places on the first ruler: its 4 is the 10 of the turned ruler, whose 0 is the 2 of the third
    zero_of_second = 4 + 10
    zero_of_third = zero_of_second - 2
    return zero_of_third + e - 1

