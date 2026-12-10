"""ข้อ 3 — from post 2 to post 8 there are 6 gaps of 2 m: 12 m.

The answer is (b − a) × gap. ``check`` walks from post to post."""

PARAMS = {'a': 2, 'b': 8, 'gap': 2}
ANSWER = 12
VARIANTS = [{'b': 10}, {'gap': 3}, {'a': 1, 'b': 5, 'gap': 4}]


def solve(a=2, b=8, gap=2):
    return (b - a) * gap


def check(a=2, b=8, gap=2):
    d = 0
    for _ in range(a, b):
        d += gap
    return d
