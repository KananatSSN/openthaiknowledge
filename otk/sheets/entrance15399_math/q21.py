"""ข้อ 21 — The limit satisfies L = 3√L, so L = 9.

``check`` follows the sequence."""
PARAMS = {'a': 3}
ANSWER = 9
VARIANTS = [{'a': 2}]


def solve(a=3):
    return a * a


def check(a=3):
    x = a
    for _ in range(100):
        x = a * x ** 0.5
    return x
