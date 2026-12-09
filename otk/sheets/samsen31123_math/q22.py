"""ข้อ 22 — Jojo meets Pipo after 25 min, so the track is 90·25 = 2250 m; he laps Tata after 50 min: (60 − v)·50 = 2250, v = 15.

The answer is Tata's speed. ``check`` tries speeds."""

from fractions import Fraction

PARAMS = {'jojo': 60, 'pipo': 30, 'meet': 25, 'lap': 50}
ANSWER = 15
VARIANTS = [{'lap': 75}, {'pipo': 40}, {'meet': 20, 'lap': 60}]


def solve(jojo=60, pipo=30, meet=25, lap=50):
    track = (jojo + pipo) * meet
    v = jojo - Fraction(track, lap)
    return int(v) if v.denominator == 1 else float(v)


def check(jojo=60, pipo=30, meet=25, lap=50):
    track = (jojo + pipo) * meet
    for v in range(0, jojo):
        if (jojo - v) * lap == track:
            return v
    return None
