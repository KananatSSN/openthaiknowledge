"""ข้อ 15 — 25 minutes there and 25 − 5 = 20 back: 45 minutes.

The answer is go + (go − less). ``check`` adds minute by minute."""

PARAMS = {'go': 25, 'less': 5}
ANSWER = 45
VARIANTS = [{'go': 30}, {'less': 8}, {'go': 12, 'less': 2}]


def solve(go=25, less=5):
    return go + go - less


def check(go=25, less=5):
    t = 0
    for _ in range(go):
        t += 1
    for _ in range(go - less):
        t += 1
    return t
