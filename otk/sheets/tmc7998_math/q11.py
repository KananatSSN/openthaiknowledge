"""ข้อ 11 — 2⁴ − 1 = 15 numbers with up to four digits, and 10000 itself: 16.

``check`` lists the numbers; e is the exponent of the limit 10ᵉ."""
PARAMS = {'e': 4}
ANSWER = 16
VARIANTS = [{'e': 5}]


def solve(e=4):
    return 2 ** e


def check(e=4):
    return sum(set(str(n)) <= {'0', '1'} for n in range(1, 10 ** e + 1))

