"""ข้อ 45 — Half the height gives half the base: 25 × 30 = 750.

``check`` searches over the height."""
PARAMS = {'base': 50}
ANSWER = 750
VARIANTS = [{'base': 40}]


def solve(base=50):
    return base * 60 / 4


def check(base=50):
    return max(h * base * (60 - h) / 60 for h in (k / 50 for k in range(3001)))
