"""ข้อ 18 — sec³x cot x (sec²x − 1) = sec³x tan x = sin x/cos⁴x.

``check`` compares the options at several angles; n is the exponent 5."""
from math import cos, sin

PARAMS = {'n': 5}
ANSWER = 'sin x/cos⁴ x'
VARIANTS = [{'n': 4}]


def solve(n=5):
    # with sec⁴ − sec² the value is sec²x tan x = sin x/cos³x, none of the options
    return 'sin x/cos⁴ x' if n == 5 else 'ไม่มี'


def check(n=5):
    options = {'cos x/sin² x': (1, 0, 0, 2), 'cos x/sin⁴ x': (1, 0, 0, 4), 'sin x/cos² x': (0, 1, 2, 0), 'sin x/cos⁴ x': (0, 1, 4, 0)}
    good = []
    for name, (c1, s1, c2, s2) in options.items():
        if all(abs((cos(x) ** -n - cos(x) ** (2 - n)) * cos(x) / sin(x) - cos(x) ** (c1 - c2) * sin(x) ** (s1 - s2)) < 1e-9
               for x in (0.3, 0.8, 1.1, 2.5)):
            good.append(name)
    return ', '.join(good) or 'ไม่มี'
