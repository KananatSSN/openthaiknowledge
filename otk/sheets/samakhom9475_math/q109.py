"""ข้อ 109 — a = 5/6, b = 0.42, c = 0.96/2.2 = 0.44, d = 1.166/2.2 = 0.53: b < c < d < a, which is none of the listed orders.

``check`` recomputes the four numbers from the ogive and the full list; f holds the numbers of families. Classes run from
0.5 to 5.5 as in the book; with the raw range 4/6 and raw quartiles 1 and 3 the listed orders fail as well."""
from statistics import mean, pstdev

PARAMS = {'f': (14, 12, 8, 4, 2)}
ANSWER = 'b < c < d < a'
VARIANTS = [{'f': (8, 8, 8, 8, 8)}]


def solve(f=(14, 12, 8, 4, 2)):
    n = sum(f)

    def quartile(k):
        need, before = k * n / 4, 0
        for v, c in enumerate(f, 1):
            if before + c >= need:
                return v - 0.5 + (need - before) / c
            before += c
    q1, q3 = quartile(1), quartile(3)
    m = sum(v * c for v, c in enumerate(f, 1)) / n
    md = sum(abs(v - m) * c for v, c in enumerate(f, 1)) / n
    sd = (sum(v * v * c for v, c in enumerate(f, 1)) / n - m * m) ** 0.5
    values = {'a': 5 / 6, 'b': (q3 - q1) / (q3 + q1), 'c': md / m, 'd': sd / m}
    return ' < '.join(sorted(values, key=values.get))


def check(f=(14, 12, 8, 4, 2)):
    data = [v for v, c in enumerate(f, 1) for _ in range(c)]

    def mark(share):
        lo, hi = 0.5, 5.5
        for _ in range(100):
            x = (lo + hi) / 2
            below = sum(min(1, max(0, x - v + 0.5)) for v in data)
            lo, hi = (x, hi) if below < share * len(data) else (lo, x)
        return lo
    m, q1, q3 = mean(data), mark(0.25), mark(0.75)
    pairs = sorted([((5.5 - 0.5) / (5.5 + 0.5), 'a'), ((q3 - q1) / (q3 + q1), 'b'),
                    (mean([abs(v - m) for v in data]) / m, 'c'), (pstdev(data) / m, 'd')])
    return ' < '.join(k for _, k in pairs)
