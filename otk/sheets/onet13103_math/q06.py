"""ข้อ 6 — 4 hours 10 minutes before 15:30 is 11:20. The answer is the pair (hour, minute).

``check`` goes backwards minute by minute; e is the time for eating."""
PARAMS = {'e': 40}
ANSWER = (11, 20)
VARIANTS = [{'e': 20}]


def solve(e=40):
    return divmod(15 * 60 + 30 - 210 - e, 60)


def check(e=40):
    h, m = 15, 30
    for _ in range(60 + 90 + e + 60):
        h, m = (h, m - 1) if m else (h - 1, 59)
    return (h, m)

