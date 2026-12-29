"""ข้อ 19 — Both break with probability 0.11 + 0.15 − 0.18 = 0.08, so at least one works with 0.92.

``check`` adds the three cases where a machine works, in hundredths."""

PARAMS = {'a': 11, 'b': 15, 'either': 18}
ANSWER = 0.92
VARIANTS = [{'a': 13}, {'b': 12}, {'either': 24}]


def solve(a=11, b=15, either=18):
    return 1 - (a + b - either) / 100


def check(a=11, b=15, either=18):
    only_a, only_b, neither = either - b, either - a, 100 - either
    return (only_a + only_b + neither) / 100
