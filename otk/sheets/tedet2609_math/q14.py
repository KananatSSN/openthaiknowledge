"""ข้อ 14 — The growth goes up by 3: 32 + 15 + 18.

``check`` adds the steps day by day; n is the 7th day."""
PARAMS = {'n': 7}
ANSWER = 65
VARIANTS = [{'n': 9}]


def solve(n=7):
    return 2 + 3 * n * (n - 1) // 2


def check(n=7):
    h = [2, 5, 11, 20, 32]
    assert [b - a for a, b in zip(h, h[1:])] == [3, 6, 9, 12]
    while len(h) < n:
        h.append(h[-1] + (h[-1] - h[-2]) + 3)
    return h[n - 1]

