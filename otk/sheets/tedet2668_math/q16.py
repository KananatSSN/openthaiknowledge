"""ข้อ 16 — Six pupils jumped 25 times; in order 2, 4, 5.

``check`` crosses out the two smallest; n is the number of pupils."""
PARAMS = {'n': 32}
ANSWER = 30
VARIANTS = [{'n': 29}]


def solve(n=32):
    bars = {10: 2, 15: 4, 20: 7, 30: 5, 35: 8}
    bars[25] = n - sum(bars.values())
    return sorted(bars, key=bars.get)[2]


def check(n=32):
    bars = {10: 2, 15: 4, 20: 7, 30: 5, 35: 8}
    bars[25] = next(v for v in range(n) if v + 2 + 4 + 7 + 5 + 8 == n)
    assert len(set(bars.values())) == 6
    for _ in range(2):
        bars.pop(min(bars, key=bars.get))
    return min(bars, key=bars.get)

