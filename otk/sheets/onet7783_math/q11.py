"""ข้อ 11 — (1 + r/200)⁴⁰ = 4/3, so r = 200((4/3)^(1/40) − 1) percent, about 1.44.

``check`` halves an interval for the rate."""

PARAMS = {'start': 30000, 'end': 40000, 'years': 20, 'times': 2}
ANSWER = 200 * ((4 / 3) ** (1 / 40) - 1)
VARIANTS = [{'end': 50000}, {'years': 10}, {'times': 4}]


def solve(start=30000, end=40000, years=20, times=2):
    return 100 * times * ((end / start) ** (1 / (years * times)) - 1)


def check(start=30000, end=40000, years=20, times=2):
    lo, hi = 0.0, 100.0
    for _ in range(100):
        r = (lo + hi) / 2
        money = start
        for _ in range(years * times):
            money += money * r / (100 * times)
        lo, hi = (r, hi) if money < end else (lo, r)
    return lo
