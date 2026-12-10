"""ข้อ 3 — by 5:45 A has gone 25 km; the other 600 km close at 180 km/h in 3 h 20 min: they meet at 9:05.

The answer is the meeting time in minutes after midnight (545 = 9:05). ``check`` steps minute by minute."""

from fractions import Fraction

PARAMS = {'dist': 625, 'va': 100, 'vb': 80, 'start': 330, 'delay': 15}
ANSWER = 545
VARIANTS = [{'delay': 45}, {'vb': 125}, {'dist': 400}]


def solve(dist=625, va=100, vb=80, start=330, delay=15):
    head = Fraction(va * delay, 60)
    t = (dist - head) / (va + vb) * 60
    v = start + delay + t
    return int(v) if v.denominator == 1 else float(v)


def check(dist=625, va=100, vb=80, start=330, delay=15):
    t, a, b = 0, Fraction(0), Fraction(0)
    while True:
        t += Fraction(1, 60)
        a = va * t / 60
        b = vb * max(Fraction(0), t - delay) / 60
        if a + b >= dist:
            v = start + t
            return int(v) if v.denominator == 1 else float(v)
