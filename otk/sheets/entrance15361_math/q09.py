"""ข้อ 9 — three-set formula: 14x − 3y + x = 240 − 60 with y = x + 20.

``check`` tries every x."""
PARAMS = {'total': 240, 'out': 60, 'd': 20}
ANSWER = 20
VARIANTS = [{'out': 36}, {'total': 180, 'd': 40}]


def solve(total=240, out=60, d=20):
    return (total - out + 3 * d) / 12


def check(total=240, out=60, d=20):
    for x in range(1, total):
        y = x + d
        only = [5 * x - 2 * y + x, 5 * x - 2 * y + x, 4 * x - 2 * y + x]
        if sum(only) + 3 * (y - x) + x == total - out:
            return x
