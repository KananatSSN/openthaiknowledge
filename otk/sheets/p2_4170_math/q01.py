"""ข้อ 1 — the short hand on 9 and the long hand on 12 in the daytime (morning) read 9 นาฬิกา (option 3).

The answer is the 24-hour reading of the short hand's number h in the morning. ``check`` counts h hours on from midnight."""

PARAMS = {'h': 9}
ANSWER = 9
VARIANTS = [{'h': 7}, {'h': 11}, {'h': 6}]


def solve(h=9):
    return h % 12


def check(h=9):
    t = 0
    for _ in range(h):
        t += 1
    return t
