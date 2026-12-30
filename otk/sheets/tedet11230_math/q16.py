"""ข้อ 16 — After the start at 5 the places are 1, 2, 4, 1, 2, 4, ….

``check`` jumps 2,017 times; n is the number of jumps."""
PARAMS = {'n': 2017}
ANSWER = 1
VARIANTS = [{'n': 2018}]


def solve(n=2017):
    return (4, 1, 2)[n % 3]


def check(n=2017):
    p = 5
    for _ in range(n):
        for _ in range(1 if p % 2 else 2):
            p = p + 1 if p < 5 else 1
    return p

