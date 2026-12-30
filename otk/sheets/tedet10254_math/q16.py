"""ข้อ 16 — 65 minutes, so 14:55.

``check`` goes back minute by minute; t is the number of timeouts of a team."""
PARAMS = {'t': 3}
ANSWER = 770
VARIANTS = [{'t': 5}]


def solve(t=3):
    start = 16 * 60 - (4 * 10 + 2 + 15 + 2 + 2 * t)
    return (start // 60) * (start % 60)


def check(t=3):
    h, m = 16, 0
    for part in (10, 2, 10, 15, 10, 2, 10) + (1, 1) * t:
        for _ in range(part):
            h, m = (h, m - 1) if m else (h - 1, 59)
    return h * m

