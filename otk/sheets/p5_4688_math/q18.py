"""ข้อ 18 — 4 litres = 4,000 cm³ fill 4,000 ÷ 500 = 8 bottles (option 3).

The answer is the number of bottles. ``check`` pours bottle by bottle."""

PARAMS = {'litres': 4, 'cap': 500}
ANSWER = 8
VARIANTS = [{'litres': 6}, {'cap': 250}, {'litres': 3, 'cap': 750}]


def solve(litres=4, cap=500):
    return litres * 1000 // cap


def check(litres=4, cap=500):
    left, n = litres * 1000, 0
    while left >= cap:
        left -= cap
        n += 1
    return n
