"""ข้อ 9 — A has 30 members, so 50 lie outside it: 37 + 20 − n = 50.

``check`` tries each n and adds the seven regions."""
PARAMS = {'union': 80}
ANSWER = 7
VARIANTS = [{'union': 77}, {'union': 82}]


def solve(union=80):
    return (42 - 5) + (28 - 8) - (union - 20 - 2 - 8)


def check(union=80):
    return next(n for n in range(0, 21)
                if 20 + 2 + 3 + (8 - 3) + n + (42 - 2 - 3 - n) + (28 - 8 - n) == union)
