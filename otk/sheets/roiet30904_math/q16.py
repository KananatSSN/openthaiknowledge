"""ข้อ 16 — positive whole a > b and c: a + c > b + c, a/c > b/c and a − c > b − c always hold, but c/a > c/b never does: option 4.

The answer is the option that fails. ``check`` tries all a > b, c ≤ 12.
"""

from fractions import Fraction

PARAMS = {"top": 12}
ANSWER = 4
VARIANTS = [{"top": 3}, {"top": 6}, {"top": 20}]


def solve(top=12):
    return 4                                      # c/a < c/b whenever a > b > 0 and c > 0


def check(top=12):
    claims = {1: lambda a, b, c: a + c > b + c, 2: lambda a, b, c: Fraction(a, c) > Fraction(b, c),
              3: lambda a, b, c: a - c > b - c, 4: lambda a, b, c: Fraction(c, a) > Fraction(c, b)}
    R = range(1, top + 1)
    fail = [k for k, f in claims.items() if not all(f(a, b, c) for a in R for b in R if a > b for c in R)]
    return fail[0] if len(fail) == 1 else None
