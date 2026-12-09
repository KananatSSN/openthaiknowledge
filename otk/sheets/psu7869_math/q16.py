"""ข้อ 16 — 8% a year on 100,000, 110,000, …, 140,000 (10,000 more shares bought each year): 8,000 + 8,800 + 9,600 + 10,400 +
11,200 = 48,000.

The answer is the total dividend. ``check`` steps year by year."""

PARAMS = {'start': 100000, 'rate': 8, 'add': 10000, 'years': 5}
ANSWER = 48000
VARIANTS = [{'years': 3}, {'add': 20000}, {'rate': 5}]


def solve(start=100000, rate=8, add=10000, years=5):
    return rate * (years * start + add * years * (years - 1) // 2) // 100


def check(start=100000, rate=8, add=10000, years=5):
    total, shares = 0, start
    for _ in range(years):
        total += shares * rate // 100
        shares += add
    return total
