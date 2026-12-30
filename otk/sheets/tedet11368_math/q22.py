"""ข้อ 22 — 5k + 2 and 8k − 3.

``check`` fills bags; f is the number missing in the last bag."""
PARAMS = {'f': 3}
ANSWER = 77
VARIANTS = [{'f': 1}]


def solve(f=3):
    good = [n for n in range(51, 100) if n % 5 == 2 and (n + f) % 8 == 0]
    assert len(good) == 1
    return good[0]


def check(f=3):
    a = {5 * k + 2 for k in range(21)}
    b = {8 * k - f for k in range(1, 14)}
    both = [n for n in a & b if 50 < n < 100]
    return both[0] if len(both) == 1 else None

