"""ข้อ 29 — 50 = 6 · 8 + 2.

``check`` works the game out from the end; n is the number of marbles."""
PARAMS = {'n': 50}
ANSWER = 8
VARIANTS = [{'n': 52}]


def solve(n=50):
    return n % (5 + 1) + 5 + 1


def check(n=50):
    win = [False]
    for k in range(1, n + 1):
        win.append(any(not win[k - t] for t in range(1, 6) if t <= k))
    first = [t for t in range(1, 6) if not win[n - t]]
    lost = [k for k in range(1, n) if not win[k]]
    assert len(first) == 1
    return first[0] + lost[1] - lost[0]

