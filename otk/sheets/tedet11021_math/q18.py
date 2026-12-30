"""ข้อ 18 — 22, 24, …, 32.

``check`` lists the sums; m is the upper limit."""
PARAMS = {'m': 18}
ANSWER = 6
VARIANTS = [{'m': 20}]


def solve(m=18):
    return len({a + b for a in range(10, m) for b in range(a + 1, m) if (a + b) % 2 == 0})


def check(m=18):
    return sum(any(10 <= a < c - a < m for a in range(c)) for c in range(2, 2 * m, 2))

