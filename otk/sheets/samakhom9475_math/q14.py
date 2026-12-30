"""ข้อ 14 — 3/9 + (2/9)(1/2) = 4/9.

``check`` counts the sides of all coins; fair is the number of ordinary coins."""
PARAMS = {'fair': 2}
ANSWER = 4 / 9
VARIANTS = [{'fair': 5}]


def solve(fair=2):
    return (3 + fair / 2) / (7 + fair)


def check(fair=2):
    coins = ['HH'] * 3 + ['TT'] * 4 + ['HT'] * fair
    sides = ''.join(coins)
    return sides.count('H') / len(sides)
