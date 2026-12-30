"""ข้อ 18 — 14:40 and 12:52.

``check`` tests all minutes of the day; a is the minute angle and b the hour angle in the mirror."""
from fractions import Fraction

PARAMS = {'a': 120, 'b': 280}
ANSWER = 108
VARIANTS = [{'a': 180, 'b': 285}]


def solve(a=120, b=280):
    minute = Fraction(360 - a, 6)
    hour = (Fraction(360 - b) - minute / 2) / 30
    flip = {'5': '2', '2': '5', '1': '1'}
    text = ''.join(flip[c] for c in reversed('5251'))
    return abs((12 + hour) * 60 + minute - int(text[:2]) * 60 - int(text[2:]))


def check(a=120, b=280):
    times = [t for t in range(6 * 60, 18 * 60) if (-6 * t) % 360 == a and (-t) % 720 == 2 * b]
    flip = str.maketrans('25', '52')
    other = [60 * h + m for h in range(24) for m in range(60) if f'{h:02}{m:02}'[::-1].translate(flip) == '5251']
    assert len(times) == len(other) == 1
    return max(times + other) - min(times + other)

