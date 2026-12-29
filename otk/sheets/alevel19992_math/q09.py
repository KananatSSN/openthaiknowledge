"""ข้อ 9 — The deposit was 37,600(1.009)⁻⁸, so the interest is 37,600(1 − (1.009)⁻⁸) baht.

``check`` halves an interval for the deposit."""

PARAMS = {'now': 37600, 'rate': 1.8, 'years': 4}
ANSWER = 37600 * (1 - 1.009 ** -8)
VARIANTS = [{'now': 50000}, {'rate': 2.4}, {'years': 6}]


def solve(now=37600, rate=1.8, years=4):
    return now * (1 - (1 + rate / 200) ** (-2 * years))


def check(now=37600, rate=1.8, years=4):
    lo, hi = 0.0, float(now)
    for _ in range(200):
        money = mid = (lo + hi) / 2
        for _ in range(2 * years):
            money += money * rate / 200
        lo, hi = (mid, hi) if money < now else (lo, mid)
    return now - lo
