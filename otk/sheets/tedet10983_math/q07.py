"""ข้อ 7 — 180 − 50.

``check`` adds the right angle; b is the angle AOB."""
PARAMS = {'b': 50}
ANSWER = 130
VARIANTS = [{'b': 40}]


def solve(b=50):
    return 180 - b


def check(b=50):
    cob = 90 - b
    return 90 + cob

