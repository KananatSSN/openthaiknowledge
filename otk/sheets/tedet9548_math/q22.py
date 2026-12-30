"""ข้อ 22 — Angles 60°, 90° and 120° divide 360°. The answer is the option number.

``check`` puts equal angles around a point; o lists the options."""
PARAMS = {'o': ['abc', 'abd', 'ace', 'bde', 'cde']}
ANSWER = 2
VARIANTS = [{'o': ['abd', 'ace', 'bde', 'cde', 'abc']}]


def solve(o=['abc', 'abd', 'ace', 'bde', 'cde']):
    sides = {'a': 3, 'b': 4, 'c': 5, 'd': 6, 'e': 8}
    return o.index(''.join(k for k, n in sides.items() if 360 % (180 - 360 / n) == 0)) + 1


def check(o=['abc', 'abd', 'ace', 'bde', 'cde']):
    angle = {'a': 60, 'b': 90, 'c': 108, 'd': 120, 'e': 135}
    good = {k for k, x in angle.items() if any(m * x == 360 for m in range(3, 7))}
    return next(k for k, s in enumerate(o, 1) if set(s) == good)

