"""ข้อ 20 — 68 baht for a 75-baht book: she must find 7 baht more (option 3).

The answer is how much more is needed (0 when the money is enough). ``check`` counts up from what she has."""

PARAMS = {'have': 68, 'price': 75}
ANSWER = 7
VARIANTS = [{'have': 70}, {'price': 90}, {'have': 45, 'price': 52}]


def solve(have=68, price=75):
    return max(0, price - have)


def check(have=68, price=75):
    k = 0
    while have + k < price:
        k += 1
    return k
