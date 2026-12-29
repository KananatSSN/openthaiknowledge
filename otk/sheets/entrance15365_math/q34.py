"""ข้อ 34 — the mean is 58.85 and the mode 54.5; Q₁ = 48.5 and Q₃ = 69.5, so half the gap is 10.5.

``check`` reads the quarters off the cumulative line."""
from fractions import Fraction as F

PARAMS = {'freq': (2, 3, 5, 4, 3, 2, 1), 'qd': 10.5}
ANSWER = 'ก, ข'
VARIANTS = [{'qd': 9}, {'freq': (1, 2, 3, 4, 5, 3, 2)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def _facts(freq):
    n = sum(freq)
    mean = F(sum(f * (35 + 9 * i) for i, f in enumerate(freq)), n)
    i = freq.index(max(freq))
    d1, d2 = freq[i] - freq[i - 1], freq[i] - freq[i + 1]
    return n, mean, F(61, 2) + 9 * i + F(9 * d1, d1 + d2)


def solve(freq=(2, 3, 5, 4, 3, 2, 1), qd=10.5):
    n, mean, mode = _facts(freq)
    qs = []
    for part in (F(n, 4), F(3 * n, 4)):
        before = 0
        for i, f in enumerate(freq):
            if before + f >= part:
                qs.append(F(61, 2) + 9 * i + 9 * (part - before) / f)
                break
            before += f
    return _label(mean > mode, (qs[1] - qs[0]) / 2 == qd)


def check(freq=(2, 3, 5, 4, 3, 2, 1), qd=10.5):
    n, mean, mode = _facts(freq)

    def place(part):
        lo, hi = 30.5, 93.5
        for _ in range(100):
            x = (lo + hi) / 2
            below = sum(f * min(max((x - 30.5 - 9 * i) / 9, 0), 1) for i, f in enumerate(freq))
            lo, hi = (x, hi) if below < part * n else (lo, x)
        return lo
    return _label(mean > mode, abs((place(0.75) - place(0.25)) / 2 - qd) < 1e-9)
