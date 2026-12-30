"""ข้อ 1 — 85,000 million more every year. The answer is the option number.

``check`` goes year by year; o is in thousand millions above 3 million millions."""
PARAMS = {'o': [350, 520, 690, 775, 860]}
ANSWER = 4
VARIANTS = [{'o': [520, 690, 775, 860, 350]}]


def solve(o=[350, 520, 690, 775, 860]):
    return o.index(95 + (180 - 95) * (2573 - 2565)) + 1


def check(o=[350, 520, 690, 775, 860]):
    money = 95
    for year in range(2565, 2573):
        money += 85
    return next(k for k, x in enumerate(o, 1) if x == money)

