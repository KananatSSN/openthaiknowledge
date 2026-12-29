"""ข้อ 34 — standard scores always have variance 1, so a = 4 and s = 2; the ages run from 23 + 1.5s to 23 + 3.5s.

``check`` measures the variance of the standard scores of sample ages and finds a from it."""
PARAMS = {'mean': 23, 'part': 4, 'low': 1.5, 'high': 3.5}
ANSWER = '26, 30'
VARIANTS = [{'part': 9}, {'mean': 25}]


def solve(mean=23, part=4, low=1.5, high=3.5):
    s = part ** 0.5
    return f'{mean + low * s:g}, {mean + high * s:g}'


def check(mean=23, part=4, low=1.5, high=3.5):
    ages = [18, 19, 21, 22, 24, 25, 32]
    m = sum(ages) / 7
    s = (sum((x - m) ** 2 for x in ages) / 7) ** 0.5
    a = part * round(sum(((x - m) / s) ** 2 for x in ages) / 7, 9)
    wide = next(k for k in range(1, 100) if k * k == a)
    return f'{mean + low * wide:g}, {mean + high * wide:g}'
