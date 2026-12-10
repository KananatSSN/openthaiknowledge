"""ข้อ 17 — coriander is the rest: 100 − 35 − 12 − 26 − 20 = 7% (option 1).

The answer is the unlabelled share. ``check`` subtracts one share at a time."""

PARAMS = {'shares': {'cabbage': 35, 'chinese_cabbage': 12, 'morning_glory': 26, 'kale': 20}}
ANSWER = 7
VARIANTS = [{'shares': {'a': 40, 'b': 30, 'c': 20}}, {'shares': {'a': 50, 'b': 25}}, {'shares': {'a': 10, 'b': 15, 'c': 25, 'd': 30}}]
NOTE = 'The shares are read from the pie chart.'


def solve(shares={'cabbage': 35, 'chinese_cabbage': 12, 'morning_glory': 26, 'kale': 20}):
    return 100 - sum(shares.values())


def check(shares={'cabbage': 35, 'chinese_cabbage': 12, 'morning_glory': 26, 'kale': 20}):
    left = 100
    for v in shares.values():
        left -= v
    return left
