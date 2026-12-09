"""ข้อ 2 — pairing 50/k with 50/(50 − k): the top is Σ 50/k and the bottom Σ 1/(k(50 − k)) = (1/50)Σ(1/k + 1/(50 − k)) = (2/50)Σ 1/k,
so the quotient is 50·50/2 = 1250, hundreds digit 2.

The answer is the hundreds digit. ``s`` is k + (50 − k). ``check`` adds the terms exactly."""

from fractions import Fraction

PARAMS = {'s': 50, 'lo': 21, 'hi': 29}
ANSWER = 2
VARIANTS = [{'s': 60, 'lo': 25, 'hi': 35}, {'s': 40, 'lo': 15, 'hi': 25}, {'s': 80, 'lo': 35, 'hi': 45}]
NOTE = 'Variants keep k + (s − k) symmetric so the denominators pair up.'


def solve(s=50, lo=21, hi=29):
    q = Fraction(s * s, 2)
    return int(q) // 100 % 10


def check(s=50, lo=21, hi=29):
    top = sum(Fraction(s, k) for k in range(lo, hi + 1))
    bot = sum(Fraction(1, k * (s - k)) for k in range(lo, hi + 1))
    q = top / bot
    return int(q) // 100 % 10
