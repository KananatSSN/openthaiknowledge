"""ข้อ 23 — 40 % of 300 is 120.

``check`` takes the other parts away; v is the 300."""
PARAMS = {'v': 300}
ANSWER = 120
VARIANTS = [{'v': 250}]


def solve(v=300):
    return v * 40 / 100


def check(v=300):
    return v - v * 25 / 100 - v * 20 / 100 - v * 15 / 100

