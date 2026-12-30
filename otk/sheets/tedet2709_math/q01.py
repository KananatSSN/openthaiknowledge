"""ข้อ 1 — 340 m in a second, 408 m in 1.2 seconds.

``check`` goes on by tenths of a second; t is the time in tenths."""
PARAMS = {'t': 12}
ANSWER = 408
VARIANTS = [{'t': 15}]


def solve(t=12):
    return 680 * t // 20


def check(t=12):
    way = 0
    for _ in range(t):
        way += 34
    return way

