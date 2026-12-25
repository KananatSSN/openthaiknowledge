"""ข้อ 21 — a = 8305/50 = 166.1 and b = 165.5 + 5(37.5 − 21)/21 ≈ 169.43.

``counts`` are the numbers of students. The answer is (a, b), b to two places. ``check`` finds b by bisection."""
PARAMS = {'counts': (6, 15, 21, 8)}
ANSWER = (166.1, 169.43)
VARIANTS = [{'counts': (10, 10, 10, 10)}, {'counts': (5, 20, 10, 5)}, {'counts': (4, 6, 18, 22)}]


def solve(counts):
    n, below = sum(counts), 0
    mean = sum((158 + 5 * i) * c for i, c in enumerate(counts)) / n
    for i, c in enumerate(counts):
        if below + c >= 0.75 * n:
            return mean, round(155.5 + 5 * i + 5 * (0.75 * n - below) / c, 2)
        below += c


def check(counts):
    n = sum(counts)
    under = lambda h: sum(c * min(1, max(0, (h - 155.5 - 5 * i) / 5)) for i, c in enumerate(counts))
    lo, hi = 155.5, 175.5
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if under(m) < 0.75 * n else (lo, m)
    return 168 + sum((-10, -5, 0, 5)[i] * c for i, c in enumerate(counts)) / n, round(lo, 2)
