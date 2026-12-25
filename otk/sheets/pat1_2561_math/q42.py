"""ข้อ 42 — "ตำแหน่งของ Q₃ เท่ากับ 13.5" is the position 3N/4, so N = 18; the median is at position 9, in 10–14:
9.5 + 5(9 − 7)/5 = 11.5.

Table, as printed: 0–4, 5–9, 10–14, 15–19, 20–24 with frequencies 4, 3, 5, a, b. ``check`` walks the cumulative
frequency graph (straight inside each class) to height N/2; a and b do not matter as the median falls before them."""
from fractions import Fraction

PARAMS = {'pos': Fraction(27, 2), 'freqs': (4, 3, 5)}
ANSWER = Fraction(23, 2)
VARIANTS = [{'pos': 12}, {'pos': 15}, {'pos': Fraction(33, 2), 'freqs': (3, 6, 7)}]


def solve(pos, freqs):
    N = Fraction(pos) * 4 / 3
    before = freqs[0] + freqs[1]
    return Fraction(19, 2) + 5 * (N / 2 - before) / freqs[2]


def check(pos, freqs):
    N = Fraction(pos) * 4 / 3
    assert N.denominator == 1
    seen = set()
    for a in range(1, int(N) - sum(freqs)):
        table = [*freqs, a, int(N) - sum(freqs) - a]

        def below(x):
            return sum(f * min(1, max(0, (x - (5 * i - 0.5)) / 5)) for i, f in enumerate(table))
        lo, hi = -0.5, 24.5
        for _ in range(80):
            m = (lo + hi) / 2
            lo, hi = (m, hi) if below(m) < N / 2 else (lo, m)
        seen.add(round(lo, 9))
    return seen.pop() if len(seen) == 1 else None
