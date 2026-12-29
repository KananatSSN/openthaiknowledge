"""ข้อ 23 — each litre of palm oil earns 3 baht and each litre of diesel loses 1: use all the palm oil and only 30 litres of diesel.

``check`` tries every whole number of litres."""
PARAMS = {'need': 150, 'price': 11}
ANSWER = 330
VARIANTS = [{'need': 180}, {'price': 10}]


def solve(need=150, price=11):
    return (price - 8) * 120 + (price - 12) * (need - 120)


def check(need=150, price=11):
    return max((price - 12) * d + (price - 8) * p for d in range(101) for p in range(121) if d + p >= need)
