"""ข้อ 7 — F closed, xₙ ∈ F, xₙ → a ⇒ a ∈ F (otherwise a lies in the open complement, with a neighbourhood missing F, yet xₙ enters it).

A proof item; the answer records whether the limit of xₙ = q − 1/n lies in F = [p, q] (closed; printed: any closed F) or (p, q) (open).
``solve`` uses closedness; ``check`` computes the limit far out and tests membership.
"""

PARAMS = {"p": 0.0, "q": 1.0, "closed": True}
ANSWER = "in F"
VARIANTS = [{"q": 5.0}, {"closed": False}, {"p": -2.0, "q": -1.0}]
NOTE = "A proof; recorded as whether the limit lies in F, for an interval F (the open variant drops the hypothesis)."


def solve(p=0.0, q=1.0, closed=True):
    return "in F" if closed else "not in F"


def check(p=0.0, q=1.0, closed=True):
    a = round(q - 1 / 10 ** 12, 9)
    inside = p <= a <= q if closed else p < a < q
    return "in F" if inside else "not in F"
