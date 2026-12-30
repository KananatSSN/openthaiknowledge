"""ข้อ 5 — 3 each time: 20 − 15 = 5.

``check`` goes back to the start; a is the 20."""
PARAMS = {'a': 20}
ANSWER = 5
VARIANTS = [{'a': 18}]


def solve(a=20):
    return a - 5 * (23 - a)


def check(a=20):
    step = 23 - a
    for _ in range(5):
        a -= step
    return a

