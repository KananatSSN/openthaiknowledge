"""ข้อ 9 — 880 > 808 (option 2).

Each side is a list of parts to add. The answer is the sign (<, = or >) that makes the statement true. ``check`` compares the totals as digit strings."""

PARAMS = {'a': [880], 'b': [808]}
ANSWER = ">"
VARIANTS = [{'b': [890]}, {'a': [808]}, {'a': [99], 'b': [100]}]


def solve(a=[880], b=[808]):
    x, y = sum(a), sum(b)
    return '<' if x < y else '>' if x > y else '='


def check(a=[880], b=[808]):
    x, y = str(sum(a)).zfill(4), str(sum(b)).zfill(4)
    return '=' if x == y else ('<' if x < y else '>')
