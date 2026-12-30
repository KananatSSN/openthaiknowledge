"""ข้อ 5 — From 1 October the price rises by about 11 until the 6th and only by 1 until the 11th. The others are wrong: 10 September loses 36 and 24 September 74 (no profit at all), 17 October lies below 15 October, and 10 is less than 55. The answer is the option number.

``check`` uses the values read from the graph; oct11 is the price on 11 October."""
PARAMS = {'oct11': 1754}
ANSWER = 3
VARIANTS = [{'oct11': 1770}]


def solve(oct11=1754):
    good = [k for k, ok in enumerate((1788 > 1824, 1764 > 1768, 1764 - 1753 > max(oct11 - 1753, 0), 1824 - 1814 > 1808 - 1753), 1) if ok]
    return good[0] if len(good) == 1 else 'ไม่มี'


def check(oct11=1754):
    sep, octo = {1: 1814, 6: 1824, 10: 1788, 24: 1750}, {1: 1753, 6: 1764, 11: oct11, 15: 1768, 17: 1764, 25: 1808}

    def gain(a, b):
        return max(b - a, 0)
    good = []
    if gain(sep[6], sep[10]) > gain(sep[6], sep[24]):
        good.append(1)
    if all(octo[d] > octo[15] for d in octo if d > 15):
        good.append(2)
    if gain(octo[1], octo[6]) > gain(octo[1], octo[11]):
        good.append(3)
    if gain(sep[1], sep[6]) > gain(octo[1], octo[25]):
        good.append(4)
    return good[0] if len(good) == 1 else 'ไม่มี'

