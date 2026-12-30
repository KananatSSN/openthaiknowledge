"""ข้อ 9 — 13:45 and 100 minutes are 15:25. The answer is the pair (hour, minute).

``check`` goes minute by minute; f is the time for frying."""
PARAMS = {'f': 10}
ANSWER = (15, 25)
VARIANTS = [{'f': 20}]


def solve(f=10):
    return divmod(13 * 60 + 45 + 90 + f, 60)


def check(f=10):
    h, m = 13, 45
    for _ in range(90 + f):
        m += 1
        if m == 60:
            h, m = h + 1, 0
    return (h, m)

