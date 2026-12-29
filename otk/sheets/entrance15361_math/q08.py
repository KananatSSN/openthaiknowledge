"""ข้อ 8 — x goes up by 2 a year (x = 1 in 2542): 2547 is x = 11 and 2548 is x = 13; c comes from the 2547 forecast.

``check`` works with the yearly rise 2c instead."""
PARAMS = {'mean': 192, 'year': 2547, 'value': 316.3, 'ask': 2548}
ANSWER = 338.9
VARIANTS = [{'ask': 2549}, {'value': 302}]


def solve(mean=192, year=2547, value=316.3, ask=2548):
    def x(y):
        return 2 * (y - 2541) - 1
    return mean + (value - mean) / x(year) * x(ask)


def check(mean=192, year=2547, value=316.3, ask=2548):
    rise = (value - mean) / (year - 2541.5)         # the line passes the mean midway between 2541 and 2542
    return value + rise * (ask - year)
