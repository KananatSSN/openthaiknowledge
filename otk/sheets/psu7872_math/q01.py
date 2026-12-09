"""ข้อ 1 — to the nearest thousand the five costs are 36,000, 45,000, 22,000, 54,000, 61,000: 218,000 baht (the exact total, 217,915,
rounds the same).

The answer is the budget. ``solve`` rounds each cost with round(); ``check`` with whole-number arithmetic."""

PARAMS = {'costs': (35511, 45212, 22350, 54315, 60527)}
ANSWER = 218000
VARIANTS = [{'costs': (35511, 45212)}, {'costs': (1499, 2501, 3500)}, {'costs': (12345, 67890, 11111)}]


def solve(costs=(35511, 45212, 22350, 54315, 60527)):
    return sum(int(round(c / 1000 + 1e-9)) * 1000 for c in costs)


def check(costs=(35511, 45212, 22350, 54315, 60527)):
    return sum((c + 500) // 1000 * 1000 for c in costs)
