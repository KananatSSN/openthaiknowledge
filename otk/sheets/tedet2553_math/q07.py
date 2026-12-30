"""ข้อ 7 — 7 − 3.

``check`` measures all distances; b is the absolute value 2."""
PARAMS = {'b': 2}
ANSWER = 4
VARIANTS = [{'b': 3}]


def solve(b=2):
    return (5 + b) - (5 - b)


def check(b=2):
    gaps = [abs(x - y) for x in (-5, 5) for y in (-b, b)]
    return max(gaps) - min(gaps)

