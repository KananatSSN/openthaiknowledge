"""ข้อ 3 — 10 + 40 + 30 + 60.

``check`` follows the plan group by group; c is the 40."""
PARAMS = {'c': 40}
ANSWER = 140
VARIANTS = [{'c': 25}]


def solve(c=40):
    return 100 + max(c, 30)


def check(c=40):
    start = {'B': 10, 'C': 10, 'D': 10}
    time = {'B': 20, 'C': c, 'D': 30}
    ready = 0
    for k in start:
        ready = max(ready, start[k] + time[k])
    return ready + 30 + 60

