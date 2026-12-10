"""ข้อ 38 — the 20 scores have median 14.5 and mean 13.25. Removing one leaves the 10th of 19 as the median: it rises (to 15) only if the
removed score is at most 14, and the mean falls only if the score is above 13.25. Of 13, 14, 15, 18 only 14 does both.

The answer is the removed score. ``solve`` uses those two conditions; ``check`` removes each option and recomputes."""

PARAMS = {'data': (3, 5, 5, 8, 9, 13, 13, 13, 14, 14, 15, 15, 15, 16, 16, 16, 18, 18, 19, 20), 'options': (13, 14, 15, 18)}
ANSWER = 14
VARIANTS = [{'options': (9, 13, 15, 16)}, {'options': (14, 15, 16, 18)}, {'data': (3, 5, 5, 8, 9, 13, 13, 13, 14, 15, 15, 15, 15, 16, 16, 16, 18, 18, 19, 20)}]


def solve(data=(3, 5, 5, 8, 9, 13, 13, 13, 14, 14, 15, 15, 15, 16, 16, 16, 18, 18, 19, 20), options=(13, 14, 15, 18)):
    s = sorted(data)
    n = len(s)
    mean = sum(s) / n
    lower_mid = s[n // 2 - 1]
    upper_mid = s[n // 2]
    hits = [v for v in options if v in s and v <= lower_mid and upper_mid > (lower_mid + upper_mid) / 2 and v > mean]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def check(data=(3, 5, 5, 8, 9, 13, 13, 13, 14, 14, 15, 15, 15, 16, 16, 16, 18, 18, 19, 20), options=(13, 14, 15, 18)):
    def med(x):
        x = sorted(x)
        n = len(x)
        return x[n // 2] if n % 2 else (x[n // 2 - 1] + x[n // 2]) / 2

    hits = []
    for v in options:
        if v not in data:
            continue
        rest = list(data)
        rest.remove(v)
        if med(rest) > med(data) and sum(rest) / len(rest) < sum(data) / len(data):
            hits.append(v)
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)
