"""ข้อ 4 — 3 + 4 = 7 < 8 = 3 + 5 (option 1).

Each side is a list of parts to add. The answer is the sign (<, = or >) that makes the statement true. ``check`` looks at the sign of left − right."""

PARAMS = {'a': [3, 4], 'b': [3, 5]}
ANSWER = "<"
VARIANTS = [{'b': [3, 4]}, {'a': [4, 5]}, {'a': [2, 6], 'b': [1, 5]}]


def solve(a=[3, 4], b=[3, 5]):
    x, y = sum(a), sum(b)
    return '<' if x < y else '>' if x > y else '='


def check(a=[3, 4], b=[3, 5]):
    d = sum(a) - sum(b)
    return '=' if d == 0 else ('>' if d > 0 else '<')
