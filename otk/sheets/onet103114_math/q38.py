"""ข้อ 38 — A group of 4 T-shirts, 2 polos and 1 shirt costs 1,300 baht; 26,000 baht is 20 groups, 140 pieces.

``check`` tries the number of shirts."""

PARAMS = {'total': 26000, 'prices': (150, 200, 300), 'times': (4, 2)}
ANSWER = 140
VARIANTS = [{'total': 13000}, {'prices': (100, 200, 200), 'total': 20000}, {'times': (2, 3), 'total': 24000}]


def solve(total=26000, prices=(150, 200, 300), times=(4, 2)):
    group = prices[0] * times[0] + prices[1] * times[1] + prices[2]
    assert total % group == 0
    return total // group * (sum(times) + 1)


def check(total=26000, prices=(150, 200, 300), times=(4, 2)):
    for s in range(1, 1000):
        sold = (times[0] * s, times[1] * s, s)
        if sum(p * k for p, k in zip(prices, sold)) == total:
            return sum(sold)
