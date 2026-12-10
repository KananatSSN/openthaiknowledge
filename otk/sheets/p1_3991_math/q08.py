"""ข้อ 8 — 3 boys and 4 hats: 3 < 4 (option 2).

Each side is a list of parts to add. The answer is the sign (<, = or >) that makes the statement true. ``check`` looks at the sign of left − right."""

PARAMS = {'a': [3], 'b': [4]}
ANSWER = "<"
VARIANTS = [{'b': [2]}, {'a': [4]}, {'a': [6], 'b': [5]}]


def solve(a=[3], b=[4]):
    x, y = sum(a), sum(b)
    return '<' if x < y else '>' if x > y else '='


def check(a=[3], b=[4]):
    d = sum(a) - sum(b)
    return '=' if d == 0 else ('>' if d > 0 else '<')
