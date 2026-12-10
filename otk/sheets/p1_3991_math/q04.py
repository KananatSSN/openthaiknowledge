"""ข้อ 4 — 4 + 5 = 9 = 8 + 1 (option 1).

Each side is a list of parts to add. The answer is the sign (<, = or >) that makes the statement true. ``check`` looks at the sign of left − right."""

PARAMS = {'a': [4, 5], 'b': [8, 1]}
ANSWER = "="
VARIANTS = [{'b': [8, 2]}, {'a': [5, 5]}, {'a': [2, 3], 'b': [1, 1]}]


def solve(a=[4, 5], b=[8, 1]):
    x, y = sum(a), sum(b)
    return '<' if x < y else '>' if x > y else '='


def check(a=[4, 5], b=[8, 1]):
    d = sum(a) - sum(b)
    return '=' if d == 0 else ('>' if d > 0 else '<')
