"""ข้อ 3 — The steps are 21, 31, 41, …

``check`` uses second differences from the other side; n is the place."""
PARAMS = {'n': 6}
ANSWER = 217
VARIANTS = [{'n': 8}]


def solve(n=6):
    a = 12
    for k in range(1, n):
        a += 10 * k + 11
    return a


def check(n=6):
    # 12, 33, 64: a(n) = 5n² + 6n + 1
    assert [5 * k * k + 6 * k + 1 for k in (1, 2, 3, 4, 5, 7)] == [12, 33, 64, 105, 156, 288]
    return 5 * n * n + 6 * n + 1

