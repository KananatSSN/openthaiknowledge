"""ข้อ 2 — 22 + 20.

``check`` adds the numbers in another order; a is the 17."""
PARAMS = {'a': 17}
ANSWER = 42
VARIANTS = [{'a': 25}]


def solve(a=17):
    return (a + 8 - 3) + (14 + (11 - 5))


def check(a=17):
    v = a
    for d in (14, 11, 8, -3, -5):
        v += d
    return v

