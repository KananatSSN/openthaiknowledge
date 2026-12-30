"""ข้อ 12 — 21 like football and 23 baseball: 21 + 23 − 12.

``check`` tries the numbers; b is the number who like both."""
PARAMS = {'b': 12}
ANSWER = 32
VARIANTS = [{'b': 16}]


def solve(b=12):
    football = b * 7 // 4
    return 2 * football + 2 - b


def check(b=12):
    for f in range(b, 200):
        if 4 * f == 7 * b:
            return (f - b) + b + (f + 2 - b)

