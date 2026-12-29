"""ข้อ 20 — x + y = 32 and 4x + 6y = 420 − 244 = 176, so y = 24.

``check`` tries every y."""
PARAMS = {'mean10': 42}
ANSWER = 24
VARIANTS = [{'mean10': 41}]


def solve(mean10=42):
    return (10 * mean10 - 3 * 48 - 5 * 20 - 4 * 32) / 2


def check(mean10=42):
    hits = [y for y in range(33) if 10 * (3 * 48 + 4 * (32 - y) + 5 * 20 + 6 * y) == mean10 * 100]
    assert len(hits) == 1
    return hits[0]
