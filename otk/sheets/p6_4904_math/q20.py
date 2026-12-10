"""ข้อ 20 — ranked by share: cabbage 35, morning glory 26, kale 20, so kale is third (option 1).

The answer is the crop with the k-th largest share. ``check`` counts how many shares are larger."""

PARAMS = {'shares': {'cabbage': 35, 'chinese_cabbage': 12, 'morning_glory': 26, 'kale': 20, 'coriander': 7}, 'k': 3}
ANSWER = "kale"
VARIANTS = [{'k': 2}, {'k': 1}, {'shares': {'cabbage': 35, 'chinese_cabbage': 12, 'morning_glory': 26, 'kale': 20, 'coriander': 7}, 'k': 5}]
NOTE = 'The shares are read from the pie chart.'


def solve(shares={'cabbage': 35, 'chinese_cabbage': 12, 'morning_glory': 26, 'kale': 20, 'coriander': 7}, k=3):
    return sorted(shares, key=lambda c: -shares[c])[k - 1]


def check(shares={'cabbage': 35, 'chinese_cabbage': 12, 'morning_glory': 26, 'kale': 20, 'coriander': 7}, k=3):
    for c, v in shares.items():
        if sum(1 for w in shares.values() if w > v) == k - 1:
            return c
    return None
