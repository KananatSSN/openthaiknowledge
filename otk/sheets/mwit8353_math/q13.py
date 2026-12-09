"""ข้อ 13 — shop A: 120 less 15% = 102 baht; shop B: 140 less 25% = 105 baht; the cheaper is shop A at 102 (option 2).

The answer is (shop, price). ``check`` takes the discount off in satang.
"""

PARAMS = {"A": (120, 15), "B": (140, 25)}
ANSWER = ("A", 102.0)
VARIANTS = [{"B": (140, 30)}, {"A": (100, 0)}, {"A": (200, 50), "B": (150, 20)}]


def solve(A=(120, 15), B=(140, 25)):
    prices = {"A": A[0] * (1 - A[1] / 100), "B": B[0] * (1 - B[1] / 100)}
    k = min(prices, key=prices.get)
    return (k, round(prices[k], 6))


def check(A=(120, 15), B=(140, 25)):
    sat = {k: v[0] * 100 - v[0] * v[1] for k, v in {"A": A, "B": B}.items()}
    k = min(sat, key=sat.get)
    return (k, sat[k] / 100)
