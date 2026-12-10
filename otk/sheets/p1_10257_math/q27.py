"""ข้อ 27 — ไอซ์ has 10 − 7 = 3 baht, so together 13 baht.

The answer is a + (a − less). ``check`` adds one baht at a time."""

PARAMS = {'a': 10, 'less': 7}
ANSWER = 13
VARIANTS = [{'a': 15}, {'less': 4}, {'a': 20, 'less': 12}]


def solve(a=10, less=7):
    return a + a - less


def check(a=10, less=7):
    t = 0
    for _ in range(a):
        t += 1
    for _ in range(a - less):
        t += 1
    return t
