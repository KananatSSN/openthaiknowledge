"""ข้อ 17 — 90 + 8 = 98, and 89 < 98 (option 2).

Each side is a list of parts to add. The answer is the sign (<, = or >) that makes the statement true. ``check`` looks at the sign of left − right."""

PARAMS = {'a': [89], 'b': [90, 8]}
ANSWER = "<"
VARIANTS = [{'b': [80, 8]}, {'a': [98]}, {'a': [99], 'b': [90, 8]}]


def solve(a=[89], b=[90, 8]):
    x, y = sum(a), sum(b)
    return '<' if x < y else '>' if x > y else '='


def check(a=[89], b=[90, 8]):
    d = sum(a) - sum(b)
    return '=' if d == 0 else ('>' if d > 0 else '<')
