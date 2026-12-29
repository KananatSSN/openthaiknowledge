"""ข้อ 33 — the mode lies in 23–26, before the median 29.17; Q₁ = 24.5 and Q₃ = 34.5 give 10/59, not 0.15.

``check`` shares each class out over its width and counts up."""
from fractions import Fraction as F

PARAMS = {'freq': (20, 60, 30, 40, 50), 'said': F(15, 100)}
ANSWER = 'ไม่มี'
VARIANTS = [{'said': F(10, 59)}, {'freq': (20, 40, 30, 50, 60)}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(freq=(20, 60, 30, 40, 50), said=F(15, 100)):
    def place(part):
        need, at = sum(freq) * F(part), F(37, 2)
        for f in freq:
            if need <= f:
                return at + 4 * need / f
            need, at = need - f, at + 4
    i = freq.index(max(freq))
    d1, d2 = freq[i] - (freq[i - 1] if i else 0), freq[i] - (freq[i + 1] if i + 1 < len(freq) else 0)
    mode = F(37, 2) + 4 * i + F(4 * d1, d1 + d2)
    q1, q3 = place(F(1, 4)), place(F(3, 4))
    return _label(mode > place(F(1, 2)), (q3 - q1) / (q3 + q1) == said)


def check(freq=(20, 60, 30, 40, 50), said=F(15, 100)):
    values = [18.5 + 4 * i + 4 * (j + 0.5) / (100 * f) for i, f in enumerate(freq) for j in range(100 * f)]
    n = len(values)

    def place(part):
        k = int(n * part)
        return (values[k - 1] + values[k]) / 2
    i = freq.index(max(freq))
    q1, q3 = place(0.25), place(0.75)
    # comparing class limits is enough: the median is never inside the fullest class here
    low, high, mid = 18.5 + 4 * i, 22.5 + 4 * i, place(0.5)
    assert not low < mid < high
    return _label(low >= mid, abs((q3 - q1) / (q3 + q1) - said) < 1e-3)
