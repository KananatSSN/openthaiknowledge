"""ข้อ 6 — They arrive at 12:05, 1 hour 25 minutes early. The answer is the pair (hours, minutes).

``check`` goes minute by minute; t is the length of the trip in minutes."""
PARAMS = {'t': 145}
ANSWER = (1, 25)
VARIANTS = [{'t': 115}]


def solve(t=145):
    return divmod(13 * 60 + 30 - 580 - t, 60)


def check(t=145):
    now, wait = 9 * 60 + 40 + t, 0
    while now < 810:
        now, wait = now + 1, wait + 1
    return (wait // 60, wait % 60)

