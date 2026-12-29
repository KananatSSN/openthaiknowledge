"""ข้อ 28 — 12 students are below 70, so a = 8 and b = 11; the 20th is 8 of 10 into 69.5–74.5: 69.5 + 4 = 73.5.

``check`` spreads the scores of each class evenly and finds the point with half of them below."""
PARAMS = {'below': 0.3, 'first': 4, 'mid': 10, 'last': 7, 'n': 40}
ANSWER = 73.5
VARIANTS = [{'below': 0.4}, {'mid': 16}]


def solve(below=0.3, first=4, mid=10, last=7, n=40):
    return 69.5 + 5 * (n / 2 - below * n) / mid


def check(below=0.3, first=4, mid=10, last=7, n=40):
    a = round(below * n) - first
    counts = (first, a, mid, n - first - a - mid - last, last)
    assert min(counts) >= 0

    def under(x):
        return sum(c * min(1, max(0, (x - 59.5 - 5 * i) / 5)) for i, c in enumerate(counts))
    lo, hi = 59.5, 84.5
    for _ in range(80):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if under(x) < n / 2 else (lo, x)
    return lo
