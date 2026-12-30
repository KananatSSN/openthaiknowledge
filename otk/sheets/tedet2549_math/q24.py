"""ข้อ 24 — 10 + 8 + 6 + 4 + 2.

``check`` lets the passengers get on and off; n is the 11 stops."""
PARAMS = {'n': 11}
ANSWER = 30
VARIANTS = [{'n': 14}]


def solve(n=11):
    return sum(range(n - 1, 0, -2))


def check(n=11):
    on = most = 0
    for stop in range(1, n + 1):
        on += (n - stop) - (stop - 1)
        most = max(most, on)
    assert on == 0
    return most

