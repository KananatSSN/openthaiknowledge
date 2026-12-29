"""ข้อ 11 — The value falls 120,000 a year; 2,000,000 − 120,000n < 500,000 needs n > 12.5: 13 years.

``check`` goes year by year."""

PARAMS = {'price': 2000000, 'after': 1880000, 'under': 500000}
ANSWER = 13
VARIANTS = [{'under': 800000}, {'after': 1900000}, {'price': 1500000, 'after': 1410000}]


def solve(price=2000000, after=1880000, under=500000):
    return (price - under) // (price - after) + 1


def check(price=2000000, after=1880000, under=500000):
    years, value = 0, price
    while value >= under:
        years, value = years + 1, value - (price - after)
    return years
