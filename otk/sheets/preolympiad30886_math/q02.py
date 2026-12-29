"""ข้อ 2 — Dividing by −2 turns the sign round, so −2a > −2b gives a < b: ข is wrong.

The multiplier is ``m``. ``check`` searches pairs for a counterexample to each option."""

PARAMS = {'m': 2}
ANSWER = 'ข'
VARIANTS = [{'m': 3}, {'m': 5}, {'m': 0.5}]


def solve(m=2):
    # (multiplier on the left side, sign claimed after dividing or multiplying): right when they agree
    claims = {'ก': (m, 1), 'ข': (-m, 1), 'ค': (-m, -1), 'ง': (-m, -1)}
    return ', '.join(k for k, (f, sign) in claims.items() if (f > 0) != (sign > 0))


def check(m=2):
    pairs = [(a, b) for a in range(-4, 5) for b in range(-4, 5)]
    rules = {'ก': lambda a, b: not m * a > m * b or a > b, 'ข': lambda a, b: not -m * a > -m * b or a > b,
             'ค': lambda a, b: not a > b or -m * a < -m * b, 'ง': lambda a, b: not a < b or -m * a > -m * b}
    return ', '.join(k for k, r in rules.items() if not all(r(a, b) for a, b in pairs))
