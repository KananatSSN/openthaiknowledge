"""ข้อ 13 — 31 − 13 − 5.

``check`` counts the days that are left; f is the 13 fine days."""
PARAMS = {'f': 13}
ANSWER = 13
VARIANTS = [{'f': 16}]


def solve(f=13):
    return 31 - f - 5


def check(f=13):
    days = ['fine'] * f + ['dull'] * 5
    rain = 0
    while len(days) < 31:
        days.append('rain')
        rain += 1
    return rain

