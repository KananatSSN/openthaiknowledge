"""ข้อ 11 — 9 − 4.

``check`` tries the sides; a is the 36."""
PARAMS = {'a': 36}
ANSWER = 5
VARIANTS = [{'a': 48}]


def solve(a=36):
    return (a - 16) // 4


def check(a=36):
    side = {4 * s: s for s in range(1, 100)}
    return side[a] - side[16]

