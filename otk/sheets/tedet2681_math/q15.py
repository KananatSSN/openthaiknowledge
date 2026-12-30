"""ข้อ 15 — Price 38 + 17 = 55 baht, 37,620 ÷ 55 = 684 sold; the profit counts the cost of all 700.

``check`` tries the number given away; p is the profit."""
PARAMS = {'p': 11020}
ANSWER = 16
VARIANTS = [{'p': 10470}]


def solve(p=11020):
    price = 26600 // 700 + 17
    sold = (26600 + p) // price
    return 700 - sold


def check(p=11020):
    return next(g for g in range(700) if (700 - g) * 17 - g * 38 == p)

