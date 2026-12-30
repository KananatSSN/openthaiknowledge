"""ข้อ 17 — Three, two and three cans are paid.

``check`` takes can after can; a is the price of drink A."""
PARAMS = {'a': 35}
ANSWER = 340
VARIANTS = [{'a': 30}]


def solve(a=35):
    return 3 * a + 2 * 50 + 3 * 45


def check(a=35):
    total = 0
    for price, pay in ((a, 2), (50, 1), (45, 3)):
        paid = 0
        for can in range(4):
            if paid < pay:
                total, paid = total + price, paid + 1
            else:
                paid = 0
    return total

