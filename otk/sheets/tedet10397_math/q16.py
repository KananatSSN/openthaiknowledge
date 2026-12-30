"""ข้อ 16 — 68 = 13 · 5 + 3 = 11 · 6 + 2.

``check`` makes bags; r is the remainder with six."""
PARAMS = {'r': 2}
ANSWER = 68
VARIANTS = [{'r': 1}]


def solve(r=2):
    good = [n for n in range(61, 80) if n % 5 == 3 and n % 6 == r]
    assert len(good) == 1
    return good[0]


def check(r=2):
    fives, sixes = {5 * k + 3 for k in range(12, 16)}, {6 * k + r for k in range(10, 14)}
    both = {n for n in fives & sixes if 60 < n < 80}
    return both.pop() if len(both) == 1 else None

