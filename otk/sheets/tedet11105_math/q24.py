"""ข้อ 24 — Departures at 12:25, 12:45, 13:05, 13:25, 13:45, 14:05 and 14:25.

``check`` looks at the trains on the way minute by minute; m is the minute of departure."""
PARAMS = {'m': 20}
ANSWER = 7
VARIANTS = [{'m': 50}]


def solve(m=20):
    go = 13 * 60 + m
    return sum(t < go + 78 and t + (60 if t % 60 == 5 else 78) > go for h in range(10, 18) for t in (60 * h + 5, 60 * h + 25, 60 * h + 45))


def check(m=20):
    met = set()
    for minute in range(78 * 2):
        now = 13 * 60 + m + minute / 2
        place = (now - 13 * 60 - m) / 78
        for h in range(10, 18):
            for start in (5, 25, 45):
                t = 60 * h + start
                long = 60 if start == 5 else 78
                other = 1 - (now - t) / long
                later = 1 - (now + 0.5 - t) / long
                if now + 0.5 >= t and other >= place and later <= place + 0.5 / 78 and later >= 0 - 1e-9:
                    met.add(t)
    return len(met)

