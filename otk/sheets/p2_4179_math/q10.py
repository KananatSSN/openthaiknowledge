"""ข้อ 10 — 200 + 30 + 6 = 236 < 263 = 200 + 60 + 3 (option 1).

Each side is a list of parts to add. The answer is the sign (<, = or >) that makes the statement true. ``check`` compares the totals as digit strings."""

PARAMS = {'a': [200, 30, 6], 'b': [200, 60, 3]}
ANSWER = "<"
VARIANTS = [{'b': [200, 30, 3]}, {'a': [200, 60, 3]}, {'a': [500, 0, 1], 'b': [400, 90, 9]}]


def solve(a=[200, 30, 6], b=[200, 60, 3]):
    x, y = sum(a), sum(b)
    return '<' if x < y else '>' if x > y else '='


def check(a=[200, 30, 6], b=[200, 60, 3]):
    x, y = str(sum(a)).zfill(4), str(sum(b)).zfill(4)
    return '=' if x == y else ('<' if x < y else '>')
