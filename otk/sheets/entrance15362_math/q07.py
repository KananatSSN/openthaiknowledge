"""ข้อ 7 — x goes up by 2 a year and is 7 in 2545, so 2547 is x = 11.

``check`` steps on year by year."""
PARAMS = {'m': 0.54, 'c': 38.85, 'year': 2547}
ANSWER = 44.79
VARIANTS = [{'year': 2546}, {'year': 2550}]


def solve(m=0.54, c=38.85, year=2547):
    return m * (2 * (year - 2538) - 7) + c


def check(m=0.54, c=38.85, year=2547):
    value = -7 * m + c
    for _ in range(2538, year):
        value += 2 * m
    return value
