"""ข้อ 21 — 2x² − 4x + 3 = y₁ is never 0 (its least value is 1), so option 5 is wrong; the others can be read off.

``low`` is the height of the turning point. The answer lists the wrong options. ``check`` samples the graphs."""

PARAMS = {'low': 1}
ANSWER = '5'
VARIANTS = [{'low': 0}, {'low': -1}]


def solve(low=1):
    # y₁ = 2(x − 1)² + low meets y₂ = low + 2 at 0 and 2
    return ', '.join(k for k, wrong in (('1', low <= 0), ('5', low != 0)) if wrong)


def check(low=1):
    xs = [k / 100 for k in range(-500, 501)]
    y = {x: 2 * (x - 1) ** 2 + low for x in xs}
    line = low + 2
    true = (all(v > 0 for v in y.values()), {x for x in xs if abs(y[x] - line) < 1e-9} == {0, 2},
            all((y[x] < line - 1e-9) == (0 < x < 2) for x in xs), line - min(y.values()) == 2,
            min(y.values()) == 0)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if not t)
