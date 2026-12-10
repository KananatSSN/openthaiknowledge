"""ข้อ 9 — x + f(x) → +∞ as x → 1⁺ ⇒ f(x) = (x + f(x)) − x > M once x + f(x) > M + 2 and x < 2, so f → +∞.

A proof item; the answer records lim (x → 1⁺) f(x) for f(x) = c/(x − 1) (c = 1). ``solve`` uses the sign of c; ``check`` evaluates
closer and closer from the right (``ssru72761_math._ana``).
"""

from otk.sheets.ssru72761_math._ana import numeric_at_point

PARAMS = {"c": 1.0}
ANSWER = "+inf"
VARIANTS = [{"c": 5.0}, {"c": 0.01}, {"c": -1.0}]
NOTE = "A proof; recorded as the limit for one f meeting the hypothesis (the c < 0 variant drops it)."


def solve(c=1.0):
    return "+inf" if c > 0 else "-inf"


def check(c=1.0):
    return numeric_at_point(lambda x: c / (x - 1), 1.0, 1)
