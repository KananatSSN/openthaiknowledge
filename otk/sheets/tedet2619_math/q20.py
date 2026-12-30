"""ข้อ 20 — 406, 416, 426 and 436.

``check`` tests the numbers; b is the 437."""
PARAMS = {'b': 437}
ANSWER = 4
VARIANTS = [{'b': 463}]


def solve(b=437):
    return (b - 1 - 406) // 10 + 1


def check(b=437):
    return sum(str(v)[0] == '4' and str(v)[2] == '6' for v in range(100, b))

