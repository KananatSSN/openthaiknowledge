"""ข้อ 8 — One lap is 2πb longer. The answer is the option number.

``check`` measures both tracks with numbers; o lists the options by the factors of a, b, πa, πb and π(a + b)."""
from math import pi

PARAMS = {'o': ((10, 'a'), (10, 'b'), (10, 'pa'), (10, 'pb'), (110, 'pab'))}
ANSWER = 4
VARIANTS = [{'o': ((10, 'pb'), (10, 'b'), (10, 'pa'), (10, 'a'), (110, 'pab'))}]


def solve(o=((10, 'a'), (10, 'b'), (10, 'pa'), (10, 'pb'), (110, 'pab'))):
    return o.index((5 * 2, 'pb')) + 1


def check(o=((10, 'a'), (10, 'b'), (10, 'pa'), (10, 'pb'), (110, 'pab'))):
    ok = []
    for k, (f, name) in enumerate(o, 1):
        fits = True
        for a, b, r in ((80, 1.2, 30), (50, 2, 11)):
            lap = lambda radius: 2 * a + 2 * pi * radius
            more = 5 * lap(r + 1.5 * b) - 5 * lap(r + 0.5 * b)
            value = {'a': a, 'b': b, 'pa': pi * a, 'pb': pi * b, 'pab': pi * (a + b)}[name]
            fits = fits and abs(f * value - more) < 1e-6
        if fits:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

