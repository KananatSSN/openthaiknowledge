"""ข้อ 22 — The new mean is 2·30 + 10 = 70; adding 10 does not change the range, which becomes 2·10 = 20.

The answer is (mean, range). ``check`` changes the marks of a made-up class."""

PARAMS = {'mean': 30, 'spread': 10, 'times': 2, 'plus': 10}
ANSWER = (70, 20)
VARIANTS = [{'plus': 5}, {'times': 3}, {'mean': 25, 'spread': 14}]


def solve(mean=30, spread=10, times=2, plus=10):
    return (times * mean + plus, times * spread)


def check(mean=30, spread=10, times=2, plus=10):
    marks = [mean - spread / 2, mean + spread / 2] + [mean] * 98
    new = [times * m + plus for m in marks]
    return (sum(new) / 100, max(new) - min(new))
