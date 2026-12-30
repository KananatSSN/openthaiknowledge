"""ข้อ 28 — The distance of the origin from the line is 2555/73 = 35, so the least value is 1225.

``check`` finds the least value along the line by ternary search; p is the 2555."""
PARAMS = {'p': 2555}
ANSWER = 1225
VARIANTS = [{'p': 1460}]


def solve(p=2555):
    return p * p / (48 * 48 + 55 * 55)


def check(p=2555):
    def size(x):
        return x * x + ((p - 48 * x) / 55) ** 2
    lo, hi = -1000.0, 1000.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if size(a) < size(b) else (a, hi)
    return round(size(lo), 6)
