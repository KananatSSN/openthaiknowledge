"""ข้อ 1.20 — Kla ends with 3,333.00, Kong 2,649.25 and Klin 3,155.25; "Kla has less than Klin" is false (statement 3).

The answer is the false statement. Money is in satang. ``check`` uses floats."""

PARAMS = {'kla': (265775, 67525), 'kong': (316875, -51950), 'klin': (293550, 21975)}
ANSWER = 3
VARIANTS = [{'klin': (293550, 51975)}, {'kong': (316875, -11950)}, {'kla': (165775, 67525)}]


def solve(kla=(265775, 67525), kong=(316875, -51950), klin=(293550, 21975)):
    a, b, c = sum(kla), sum(kong), sum(klin)
    sts = [a > b, b < c < a, b < a < c, b < c and b < a]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)


def check(kla=(265775, 67525), kong=(316875, -51950), klin=(293550, 21975)):
    a, b, c = (sum(x) / 100 for x in (kla, kong, klin))
    sts = [a - b > 0, c - b > 0 and a - c > 0, c - a > 0 and a - b > 0, c - b > 0 and a - b > 0]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else (tuple(bad) if bad else 0)
