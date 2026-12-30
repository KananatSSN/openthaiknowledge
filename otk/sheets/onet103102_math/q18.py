"""ข้อ 18 — 12 trees in each of 12 rows: 144.

``check`` puts down every tree; a is the 110."""
PARAMS = {'a': 110}
ANSWER = 144
VARIANTS = [{'a': 80}]


def solve(a=110):
    return (a // 10 + 1) ** 2


def check(a=110):
    return len({(x, y) for x in range(0, a + 1, 10) for y in range(0, a + 1, 10)})

