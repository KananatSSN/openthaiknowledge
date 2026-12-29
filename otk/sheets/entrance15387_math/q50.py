"""ข้อ 50 — the integral is a/(a + 1), so a = 19.

``check`` finds a by halving, adding strips of the integral."""
PARAMS = {'v': 0.95}
ANSWER = '3'
VARIANTS = [{'v': 0.9}, {'v': 0.8}]


def solve(v=0.95):
    a = round(v / (1 - v), 9)
    # 9 for v = 0.9 is the end of the first interval
    return ', '.join(str(i) for i, (p, q) in enumerate(((0, 9), (10, 18), (19, 25), (26, 1e9)), 1) if p <= a <= q)


def check(v=0.95):
    def area(a, n=400):
        h = a / n
        return sum(h / 6 * ((x / a) ** a + 4 * ((x + h / 2) / a) ** a + ((x + h) / a) ** a) for x in (i * h for i in range(n)))
    lo, hi = 1.0, 100.0
    for _ in range(40):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if area(a) < v else (lo, a)
    a = round(lo, 3)
    return ', '.join(str(i) for i, (p, q) in enumerate(((0, 9), (10, 18), (19, 25), (26, 1e9)), 1) if p <= a <= q)
