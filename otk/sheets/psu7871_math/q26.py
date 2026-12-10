"""ข้อ 26 — a₁a₃a₅a₇a₉ = a₅⁵ = 1 gives a₅ = 1, and (ln aₙ)/n → ln r = 5: ln a₅₀₀ = 495 · 5 = 2475.

The answer is ln a_ask. ``check`` builds ln aₙ term by term and reads the limit from a far term."""

PARAMS = {'lim': 5, 'ask': 500}
ANSWER = 2475
VARIANTS = [{'lim': 3}, {'ask': 100}, {'lim': 2, 'ask': 1000}]


def solve(lim=5, ask=500):
    return (ask - 5) * lim


def check(lim=5, ask=500):
    for l1 in range(-1000, 1001):
        ln = [l1 + (k - 1) * lim for k in range(1, 10)]
        if ln[0] + ln[2] + ln[4] + ln[6] + ln[8] == 0:
            far = l1 + (10 ** 6 - 1) * lim
            assert abs(far / 10 ** 6 - lim) < 1e-3
            return l1 + (ask - 1) * lim
    return None
