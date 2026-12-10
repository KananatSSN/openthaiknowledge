"""ข้อ 13 — days 4–7 bring 1008 eggs at 5 baht (5040) and days 1–3 bring 753 at 4 baht (3012): 2028 more after the rise.

The answer is the difference. ``check`` prices each day."""

PARAMS = {'eggs': (266, 247, 240, 263, 257, 249, 239), 'price': 4, 'rise': 1, 'split': 3}
ANSWER = 2028
VARIANTS = [{'rise': 2}, {'split': 4}, {'eggs': (266, 247, 240, 263, 257, 249, 300)}]
NOTE = 'Read as income on days after the rise minus income before it (the other reading, 1008, is not a choice).'


def solve(eggs=(266, 247, 240, 263, 257, 249, 239), price=4, rise=1, split=3):
    return sum(eggs[split:]) * (price + rise) - sum(eggs[:split]) * price


def check(eggs=(266, 247, 240, 263, 257, 249, 239), price=4, rise=1, split=3):
    return sum(e * ((price + rise) if i >= split else -price) for i, e in enumerate(eggs))
