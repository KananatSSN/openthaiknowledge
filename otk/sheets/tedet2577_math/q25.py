"""ข้อ 25 — 2 · 3.

``check`` computes the powers; e is the 49."""
PARAMS = {'e': 49}
ANSWER = 6
VARIANTS = [{'e': 50}]


def solve(e=49):
    return (7, 9, 3, 1)[(e - 1) % 4] * 6 % 10 * ((3, 9, 7, 1)[(e - 1) % 4] * 1 % 10)


def check(e=49):
    return int(str(7 ** e * 8 ** 64)[-1]) * int(str(13 ** e * 19 ** 64)[-1])

