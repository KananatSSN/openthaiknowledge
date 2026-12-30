"""ข้อ 10 — From 90 to 112.

``check`` counts the small marks; e is the right end."""
PARAMS = {'e': 112}
ANSWER = 22
VARIANTS = [{'e': 117}]


def solve(e=112):
    return e - 90


def check(e=112):
    return len(range(90, e))

