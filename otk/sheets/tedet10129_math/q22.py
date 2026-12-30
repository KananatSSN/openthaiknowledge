"""ข้อ 22 — 30 baht more each year. The answer is the option number.

``check`` goes year by year; o lists the years."""
PARAMS = {'o': [2563, 2564, 2565, 2566, 2567]}
ANSWER = 4
VARIANTS = [{'o': [2564, 2565, 2566, 2567, 2563]}]


def solve(o=[2563, 2564, 2565, 2566, 2567]):
    step = (775 - 625) // 5
    return o.index(2556 + (900 - 625) // step + 1) + 1


def check(o=[2563, 2564, 2565, 2566, 2567]):
    year, pay = 2561, 775
    while pay <= 900:
        year, pay = year + 1, pay + 30
    return next(k for k, y in enumerate(o, 1) if y == year)

