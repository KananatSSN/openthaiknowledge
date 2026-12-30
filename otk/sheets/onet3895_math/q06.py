"""ข้อ 6 — In seconds: 4272, 4320, 4320, 4273. The answer is the option number.

``check`` compares in minutes and seconds; s is the 12 seconds."""
PARAMS = {'s': 12}
ANSWER = 1
VARIANTS = [{'s': 14}]


def solve(s=12):
    t = (71 * 60 + s, 4320, 4320, 4273)
    return t.index(min(t)) + 1


def check(s=12):
    t = ((71, s), (72, 0), (72, 0), divmod(4273, 60))
    return min(range(1, 5), key=lambda k: t[k - 1])

