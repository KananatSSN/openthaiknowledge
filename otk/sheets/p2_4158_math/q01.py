"""ข้อ 1 — the short hand on 4 in the daytime (afternoon) is 16 นาฬิกา (option 3).

The answer is the 24-hour reading of hour h after noon. ``check`` counts on h hours from 12."""

PARAMS = {'h': 4}
ANSWER = 16
VARIANTS = [{'h': 2}, {'h': 5}, {'h': 1}]


def solve(h=4):
    return 12 + h


def check(h=4):
    t = 12
    for _ in range(h):
        t += 1
    return t
