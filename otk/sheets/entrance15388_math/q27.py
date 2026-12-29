"""ข้อ 27 — the line is s = 10t − 10.

``check`` solves the normal equations."""
PARAMS = {'t': 1.5}
ANSWER = 5
VARIANTS = [{'t': 3.5}, {'t': 6}]


def solve(t=1.5):
    ts, s = (1, 2, 3, 4), (2, 8, 18, 32)
    mt, ms = sum(ts) / 4, sum(s) / 4
    b = sum((x - mt) * (y - ms) for x, y in zip(ts, s)) / sum((x - mt) ** 2 for x in ts)
    return ms + b * (t - mt)


def check(t=1.5):
    ts, s = (1, 2, 3, 4), (2, 8, 18, 32)
    n, st, stt, ss, sst = 4, sum(ts), sum(x * x for x in ts), sum(s), sum(x * y for x, y in zip(ts, s))
    d = n * stt - st * st
    return (ss * stt - st * sst) / d + (n * sst - st * ss) / d * t
