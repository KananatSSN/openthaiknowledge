"""ข้อ 24 — 9 to the power of 7.

``check`` keeps the last digit; n is the number in every group."""
PARAMS = {'n': 9}
ANSWER = 9
VARIANTS = [{'n': 7}]


def solve(n=9):
    return pow(n, 7, 10)


def check(n=9):
    things = n
    for _ in ('trees', 'branches', 'nests', 'birds', 'chicks', 'feathers'):
        things = things * n
    return int(str(things)[-1])

