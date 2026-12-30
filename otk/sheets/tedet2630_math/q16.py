"""ข้อ 16 — 19 · 3.

``check`` counts the workers item by item; v is the 23 kinds of vegetables."""
PARAMS = {'v': 23}
ANSWER = 57
VARIANTS = [{'v': 21}]


def solve(v=23):
    return 3 * (v - 4)


def check(v=23):
    workers, fruit = 0, 0
    while fruit + 4 < v:
        fruit += 1
        workers += 3
    return workers

