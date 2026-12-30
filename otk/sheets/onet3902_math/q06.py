"""ข้อ 6 — 5 hours 50 minutes before 16:30 is 10:40. The answer is the pair (hour, minute).

``check`` goes backwards minute by minute; s is the time for shopping."""
PARAMS = {'s': 50}
ANSWER = (10, 40)
VARIANTS = [{'s': 30}]


def solve(s=50):
    return divmod(16 * 60 + 30 - 300 - s, 60)


def check(s=50):
    h, m = 16, 30
    for _ in range(100 + 120 + 80 + s):
        h, m = (h, m - 1) if m else (h - 1, 59)
    return (h, m)

