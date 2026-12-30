"""ข้อ 3 — 45 · 105 − 4,605.

``check`` moves the train second by second; b is the length of the bridge."""
PARAMS = {'b': 4605}
ANSWER = 120
VARIANTS = [{'b': 4555}]


def solve(b=4605):
    return 45 * (60 + 45) - b


def check(b=4605):
    front = 0
    for _ in range(105):
        front += 45
    return front - b

