"""ข้อ 15 — The new candle holds 4 · 1/2 = 2 old ones.

``check`` measures candles with numbers; n is the 10."""
PARAMS = {'n': 10}
ANSWER = 5
VARIANTS = [{'n': 14}]


def solve(n=10):
    return n / (2 ** 2 / 2)


def check(n=10):
    wax = n * 3 ** 2 * 8
    one = (2 * 3) ** 2 * 4
    count = 0
    while wax >= one:
        wax -= one
        count += 1
    return count

