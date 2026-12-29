"""ข้อ 41 — 105.5/1.1 = 95.9 against 99: down 3.1.

``check`` finds the real wage by asking what grows to 105.5."""
PARAMS = {'index': 110}
ANSWER = '3'
VARIANTS = [{'index': 100}]


def _pick(d):
    return ', '.join(str(i) for i, v in enumerate((2.8, 6.5, -3.1, -9.9), 1) if abs(d - v) < 0.05)


def solve(index=110):
    return _pick((6.5 * 7 + 60) * 100 / index - (6.5 * 6 + 60))


def check(index=110):
    def wage(year):
        return 6.5 * (year - 2529) + 60
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if m * index / 100 < wage(2536) else (lo, m)
    return _pick(lo - wage(2535))
