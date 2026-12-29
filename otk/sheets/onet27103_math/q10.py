"""ข้อ 10 — (1 + r/400)²⁰ = 3/2, so r = 400((3/2)^(1/20) − 1) percent, about 8.19.

``check`` halves an interval for the rate."""

PARAMS = {'start': 10000, 'end': 15000, 'years': 5, 'times': 4}
ANSWER = 400 * (1.5 ** (1 / 20) - 1)
VARIANTS = [{'end': 20000}, {'years': 8}, {'times': 12}]


def solve(start=10000, end=15000, years=5, times=4):
    return 100 * times * ((end / start) ** (1 / (years * times)) - 1)


def check(start=10000, end=15000, years=5, times=4):
    lo, hi = 0.0, 100.0
    for _ in range(100):
        r = (lo + hi) / 2
        money = start
        for _ in range(years * times):
            money += money * r / (100 * times)
        lo, hi = (r, hi) if money < end else (lo, r)
    return lo
