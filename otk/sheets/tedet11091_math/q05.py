"""ข้อ 5 — 19/20 is more than 53/100. The answer is the option number.

``check`` works in hundredths; o lists the pairs, the smaller planet first."""
from fractions import Fraction

PARAMS = {'o': [('Mercury', 'Venus'), ('Mercury', 'Mars'), ('Venus', 'Mars'), ('Saturn', 'Jupiter'), ('Neptune', 'Uranus')]}
ANSWER = 3
VARIANTS = [{'o': [('Mercury', 'Mars'), ('Venus', 'Mars'), ('Saturn', 'Jupiter'), ('Neptune', 'Uranus'), ('Mercury', 'Venus')]}]


def solve(o=[('Mercury', 'Venus'), ('Mercury', 'Mars'), ('Venus', 'Mars'), ('Saturn', 'Jupiter'), ('Neptune', 'Uranus')]):
    size = {'Mercury': Fraction(19, 50), 'Venus': Fraction(19, 20), 'Mars': Fraction(53, 100), 'Jupiter': 11 + Fraction(21, 100), 'Saturn': 9 + Fraction(9, 20), 'Uranus': 4 + Fraction(1, 100), 'Neptune': 3 + Fraction(13, 25)}
    return next(k for k, (a, b) in enumerate(o, 1) if size[a] >= size[b])


def check(o=[('Mercury', 'Venus'), ('Mercury', 'Mars'), ('Venus', 'Mars'), ('Saturn', 'Jupiter'), ('Neptune', 'Uranus')]):
    order = sorted([(38, 'Mercury'), (95, 'Venus'), (53, 'Mars'), (1121, 'Jupiter'), (945, 'Saturn'), (401, 'Uranus'), (352, 'Neptune')])
    names = [name for _, name in order]
    return next(k for k, (a, b) in enumerate(o, 1) if names.index(a) > names.index(b))

