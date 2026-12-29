"""ข้อ 58 — The variance is (n² − 1)d²/12 = 120 · 25/12 = 250.

``check`` computes it for a chosen a."""
PARAMS = {'d': 5}
ANSWER = 250
VARIANTS = [{'d': 3}]


def solve(d=5):
    return (11 ** 2 - 1) * d * d / 12


def check(d=5):
    data = [7 + k * d for k in range(11)]
    mean = sum(data) / 11
    return sum((x - mean) ** 2 for x in data) / 11
