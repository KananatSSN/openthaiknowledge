"""ข้อ 5 — b = a/(a + 1), so a/b² − b/a² − ab = ((a + 1)³ − 1 − a³)/(a(a + 1)) = 3 for every admissible a.

The answer is the tuple of possible values. ``solve`` uses the simplification; ``check`` evaluates at the sample values of a."""

PARAMS = {'samples': (2.0, -3.0, 0.5)}
ANSWER = (3,)
VARIANTS = [{'samples': (7.0,)}, {'samples': (-0.25, 10.0)}, {'samples': (1.5, -5.0, 4.0)}]
NOTE = 'The expression is constant; the parameters only choose where the check evaluates it.'


def solve(samples=(2.0, -3.0, 0.5)):
    return (3,)


def check(samples=(2.0, -3.0, 0.5)):
    vals = set()
    for a in samples:
        b = a / (a + 1)
        assert abs(a - b * (a + 1)) < 1e-12
        vals.add(round(a / b ** 2 - b / a ** 2 - a * b, 9))
    return tuple(int(v) if v == int(v) else v for v in sorted(vals))
