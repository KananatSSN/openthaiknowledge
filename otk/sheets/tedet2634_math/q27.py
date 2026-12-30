"""ข้อ 27 — The differences 1, 8, 15, 22, 29, 36 grow by 7.

``check`` tries the numbers for a constant second difference; a is the first number."""
PARAMS = {'a': 5}
ANSWER = 80
VARIANTS = [{'a': 9}]


def solve(a=5):
    v, d = a, 1
    for _ in range(5):
        v, d = v + d, d + 7
    return v


def check(a=5):
    for v in range(1000):
        row = [a, a + 1, a + 9, a + 24, a + 46, v, a + 111]
        d = [y - x for x, y in zip(row, row[1:])]
        if len({y - x for x, y in zip(d, d[1:])}) == 1:
            return v
    return None

