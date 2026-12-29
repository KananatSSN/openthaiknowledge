"""ข้อ 12 — x = 2 or −4; only −4 lies between −5 and 1, and −4·4 = −16.

``check`` tries the integers in the interval."""
PARAMS = {'d': 3}
ANSWER = -16
VARIANTS = [{'d': 2}]                           # x = −3 (1 is not inside)


def solve(d=3):
    x = -1 - d
    return -x * x


def check(d=3):
    x, = [x for x in range(-4, 1) if abs(x + 1) == d]
    return x * abs(x)
