"""ข้อ 24 — rainfall 30, 50, 45, 60, 65, 40, 55, 50, 25, 45: range 40, mean 46.5, mean − min = 21.5 (not 20.5, statement 3 is false),
days 4 + 9 = 85 < days 8 + 10 = 95.

The answer is the false statement. The points are read from the graph. ``check`` recomputes in floats."""

from fractions import Fraction

PARAMS = {'rain': (30, 50, 45, 60, 65, 40, 55, 50, 25, 45)}
ANSWER = 3
VARIANTS = [{'rain': (30, 50, 45, 60, 65, 40, 55, 50, 25, 55)}, {'rain': (20, 50, 45, 60, 60, 40, 55, 50, 25, 45)}, {'rain': (30, 50, 45, 60, 65, 40, 55, 50, 26, 44)}]
NOTE = 'Variants move points so a single statement stays false.'


def solve(rain=(30, 50, 45, 60, 65, 40, 55, 50, 25, 45)):
    r = [Fraction(x) for x in rain]
    mean = sum(r) / len(r)
    sts = [max(r) - min(r) == 40, mean == Fraction(93, 2), mean - min(r) == Fraction(41, 2), r[3] + r[8] < r[7] + r[9]]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(rain=(30, 50, 45, 60, 65, 40, 55, 50, 25, 45)):
    mean = sum(rain) / len(rain)
    sts = [abs(max(rain) - min(rain) - 40) < 1e-9, abs(mean - 46.5) < 1e-9, abs(mean - min(rain) - 20.5) < 1e-9,
           rain[3] + rain[8] < rain[7] + rain[9]]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
