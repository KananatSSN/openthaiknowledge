"""ข้อ 25 — the class 30,000 – 49,999 is the modal one and is twice as wide. Mode 29,999.5 + 20,000·½ = 39,999.50; median
29,999.5 + 20,000·10/25 = 37,999.50: both are right.

The mode uses heights per 10,000 baht: 0.5, 1, 1.25, 1 for each 10 people. ``freq`` are the frequencies and ``claims`` the two
values. ``check`` crosses the lines on the histogram and bisects the ogive."""
from fractions import Fraction

PARAMS = {'freq': (5, 10, 25, 10), 'claims': ('39999.5', '37999.5')}
ANSWER = 'กข'
VARIANTS = [{'freq': (5, 8, 30, 7)}, {'claims': ('39999.5', '38000')}, {'freq': (10, 10, 24, 6), 'claims': ('37999.5', '40000')}]
EDGES = (Fraction('9999.5'), Fraction('19999.5'), Fraction('29999.5'), Fraction('49999.5'), Fraction('59999.5'))


def solve(freq, claims):
    width = [b - a for a, b in zip(EDGES, EDGES[1:])]
    h = [Fraction(f) / w for f, w in zip(freq, width)]
    i = h.index(max(h))
    d1 = h[i] - (h[i - 1] if i else 0)
    d2 = h[i] - (h[i + 1] if i < 3 else 0)
    mode = EDGES[i] + width[i] * d1 / (d1 + d2)
    need, j = Fraction(sum(freq), 2), 0
    while need > freq[j]:
        need -= freq[j]
        j += 1
    facts = (mode, EDGES[j] + width[j] * need / freq[j])
    return ''.join(n for n, f, c in zip('กข', facts, claims) if f == Fraction(c)) or 'ไม่มี'


def check(freq, claims):
    e = [float(v) for v in EDGES]
    h = [0.0] + [f / (b - a) for f, a, b in zip(freq, e, e[1:])] + [0.0]
    i = max(range(1, 5), key=lambda k: h[k])
    lo, hi = e[i - 1], e[i]
    a, b = lo, hi
    for _ in range(80):                                  # rising line (lo, left height) → (hi, h) meets the falling one
        x = (a + b) / 2
        t = (x - lo) / (hi - lo)
        up, down = h[i - 1] + t * (h[i] - h[i - 1]), h[i] + t * (h[i + 1] - h[i])
        a, b = (x, b) if up < down else (a, x)
    below = lambda x: sum(f * min(1.0, max(0.0, (x - p) / (q - p))) for f, p, q in zip(freq, e, e[1:]))
    u, v = e[0], e[-1]
    for _ in range(80):
        x = (u + v) / 2
        u, v = (x, v) if below(x) < sum(freq) / 2 else (u, x)
    return ''.join(n for n, f, c in zip('กข', (a, u), claims) if abs(f - float(c)) < 1e-3) or 'ไม่มี'
