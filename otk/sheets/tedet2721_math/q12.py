"""ข้อ 12 — 850 · 35 + 350 · 33. The answer is the option number.

``check`` takes income and costs apart; o lists the options."""
PARAMS = {'o': (40250, 41300, 42050, 43050, 44400)}
ANSWER = 2
VARIANTS = [{'o': (40250, 42050, 43050, 44400, 41300)}]


def solve(o=(40250, 41300, 42050, 43050, 44400)):
    return o.index((1200 - 350) * (60 - 25) + 350 * (55 - 22)) + 1


def check(o=(40250, 41300, 42050, 43050, 44400)):
    income, cost = 1200 * 60 - 350 * 5, 1200 * 25 - 350 * 3
    return next(k for k, x in enumerate(o, 1) if x == income - cost)

