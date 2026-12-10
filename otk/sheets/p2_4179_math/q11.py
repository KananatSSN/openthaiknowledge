"""ข้อ 11 — 500 + 40 + 3 = 543 > 435 = 400 + 30 + 5 (option 2).

Each side is a list of parts to add. The answer is the sign (<, = or >) that makes the statement true. ``check`` compares the totals as digit strings."""

PARAMS = {'a': [500, 40, 3], 'b': [400, 30, 5]}
ANSWER = ">"
VARIANTS = [{'b': [500, 40, 5]}, {'a': [400, 30, 5]}, {'a': [100, 0, 0], 'b': [90, 9, 1]}]


def solve(a=[500, 40, 3], b=[400, 30, 5]):
    x, y = sum(a), sum(b)
    return '<' if x < y else '>' if x > y else '='


def check(a=[500, 40, 3], b=[400, 30, 5]):
    x, y = str(sum(a)).zfill(4), str(sum(b)).zfill(4)
    return '=' if x == y else ('<' if x < y else '>')
