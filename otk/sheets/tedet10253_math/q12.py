"""ข้อ 12 — 4:04 and 10:33.

``check`` adds part by part; m is the minute of the arrival in Nakhon Sawan."""
PARAMS = {'m': 14}
ANSWER = 389
VARIANTS = [{'m': 9}]


def solve(m=14):
    return (22 * 60 + 15 - 11 * 60 - 42) - (13 * 60 + m - 9 * 60 - 10)


def check(m=14):
    def minutes(h, a, k, b):
        t = 0
        while (h, a) != (k, b):
            a, t = a + 1, t + 1
            if a == 60:
                h, a = h + 1, 0
        return t


    return minutes(11, 42, 22, 15) - minutes(9, 10, 13, m)

