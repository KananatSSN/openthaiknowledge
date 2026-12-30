"""ข้อ 25 — 800 m at 32 m a second.

``check`` moves the train second by second; t is the length of the tunnel."""
PARAMS = {'t': 660}
ANSWER = 25
VARIANTS = [{'t': 820}]


def solve(t=660):
    return (t + 140) // (1920 // 60)


def check(t=660):
    back, seconds = -140, 0
    while back < t:
        back += 32
        seconds += 1
    return seconds if back == t else None

