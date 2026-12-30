"""ข้อ 20 — 23, then 31, then 26.

``check`` tries the number of Ko; t is the 30."""
PARAMS = {'t': 30}
ANSWER = 26
VARIANTS = [{'t': 34}]


def solve(t=30):
    return t - 7 + 8 - 5


def check(t=30):
    for ko in range(100):
        sai = ko + 8
        if ko + 7 == t:
            return next(je for je in range(200) if je + 5 == sai)
    return None

