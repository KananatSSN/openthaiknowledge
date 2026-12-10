"""ข้อ 4 — 50,000 + 1,000 + 300 + 40 + 5 = 51,345, so the sign is = (option 4).

The answer is the sign among <, = and > that makes the statement true. ``check`` compares digit strings."""

PARAMS = {'left': 51345, 'parts': [50000, 1000, 300, 40, 5]}
ANSWER = "="
VARIANTS = [{'left': 51354}, {'parts': [50000, 1000, 400, 40, 5]}, {'left': 9999, 'parts': [9000, 900, 90, 9]}]


def solve(left=51345, parts=[50000, 1000, 300, 40, 5]):
    r = sum(parts)
    return '<' if left < r else '>' if left > r else '='


def check(left=51345, parts=[50000, 1000, 300, 40, 5]):
    a, b = str(left), str(sum(parts))
    a, b = a.zfill(len(b)), b.zfill(len(a))
    return '=' if a == b else ('<' if a < b else '>')
