"""ข้อ 63 — Q₁ = 39.5 + 10 · 3.5/7 = 44.5, Q₃ = 59.5 + 10 · 1.5/3 = 64.5: 20/109 = 0.1835.

``check`` finds the marks on the ogive by bisection; f is the frequency of 40–49."""
PARAMS = {'f': 7}
ANSWER = 20 / 109
VARIANTS = [{'f': 11}]


def solve(f=7):
    n = 23 + f
    q1 = 39.5 + 10 * (n / 4 - 4) / f
    # f = 11: the third quartile 25.5 falls in 60–69 as well
    q3 = 59.5 + 10 * (3 * n / 4 - 14 - f) / 3
    return (q3 - q1) / (q3 + q1)


def check(f=7):
    counts = (4, f, 10, 3, 2, 4)

    def below(x):
        return sum(c * min(1, max(0, (x - 29.5 - 10 * k) / 10)) for k, c in enumerate(counts))

    def mark(share):
        lo, hi = 29.5, 89.5
        for _ in range(100):
            x = (lo + hi) / 2
            lo, hi = (x, hi) if below(x) < share * sum(counts) else (lo, x)
        return lo
    a, b = mark(1 / 4), mark(3 / 4)
    return (b - a) / (b + a)
