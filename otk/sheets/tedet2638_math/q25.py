"""ข้อ 25 — Black cat, brown dog, grey dog, white cat.

``check`` tries all orders; g is the price 70 of the grey dog."""
from itertools import permutations

PARAMS = {'g': 70}
ANSWER = 139
VARIANTS = [{'g': 75}]


def solve(g=70):
    row = (69, 89, g, 50)
    return row[0] + row[2]


def check(g=70):
    price = {'white': 50, 'black': 69, 'grey': g, 'brown': 89}
    found = set()
    for row in permutations(price):
        at = {x: k for k, x in enumerate(row)}
        if abs(at['white'] - at['black']) > 1 and abs(at['grey'] - at['brown']) == 1 and at['brown'] == at['black'] + 1:
            found.add(price[row[0]] + price[row[2]])
    return found.pop() if len(found) == 1 else None

