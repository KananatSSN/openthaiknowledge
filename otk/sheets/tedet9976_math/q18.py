"""ข้อ 18 — 90 − 45 − 30.

``check`` turns the paper; t is the 30°."""
PARAMS = {'t': 30}
ANSWER = 15
VARIANTS = [{'t': 20}]


def solve(t=30):
    return 90 - 45 - t


def check(t=30):
    # edges on the left: at 180° in the first paper, then turned clockwise
    edge = 180
    for turn in (45, t):
        edge -= turn
    return edge - 90

