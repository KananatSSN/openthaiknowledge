"""ข้อ 8 — From 5 to 11.

``check`` counts the centimetres; e is the tip at 11."""
PARAMS = {'e': 11}
ANSWER = 6
VARIANTS = [{'e': 13}]


def solve(e=11):
    return e - 5


def check(e=11):
    return len(range(5, e))

