"""ข้อ 16 — 49 days are 7 weeks; the last week has 20 · 2⁶ = 1,280 km.

``check`` goes week by week."""

PARAMS = {'days': 49, 'first': 20, 'times': 2}
ANSWER = 1280
VARIANTS = [{'days': 35}, {'first': 15}, {'days': 28, 'times': 3}]


def solve(days=49, first=20, times=2):
    return first * times ** (days // 7 - 1)


def check(days=49, first=20, times=2):
    km = [first]
    for _ in range(8, days, 7):
        km.append(km[-1] * times)
    return km[-1]
