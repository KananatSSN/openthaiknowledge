"""ข้อ 17 — Nine even and six odd numbers: the mean can move by (81 + 42)/15 = 8.2 each way, 16.4 in all.

``check`` shifts the data and compares the means; e is the error of the even numbers."""
PARAMS = {'e': 9}
ANSWER = 16.4
VARIANTS = [{'e': 4}]


def solve(e=9):
    return 2 * (9 * e + 6 * 7) / 15


def check(e=9):
    data = (412, 319, 408, 443, 385, 424, 379, 516, 449, 430, 334, 326, 444, 468, 431)
    means = [sum(x + s * (7 if x % 2 else e) for x in data) / len(data) for s in (-1, 1)]
    return round(means[1] - means[0], 9)
