"""ข้อ 7 — A open and nonempty ⇒ inf A, sup A ∉ A (where they exist): a point of A has a neighbourhood in A, so it cannot be an upper or
lower bound.

A proof item; the answer records (inf A ∈ A?, sup A ∈ A?) for A = (p, q) (open; printed: any open A) or [p, q] (closed). ``solve`` uses
openness; ``check`` finds the bounds by bisection on membership and tests them.
"""

PARAMS = {"p": 0.0, "q": 1.0, "closed": False}
ANSWER = (False, False)
VARIANTS = [{"q": 5.0}, {"closed": True}, {"p": -3.0, "q": -1.0}]
NOTE = "A proof; recorded for an interval A (the closed variant drops the hypothesis)."


def solve(p=0.0, q=1.0, closed=False):
    return (closed, closed)


def check(p=0.0, q=1.0, closed=False):
    def inA(x):
        return p <= x <= q if closed else p < x < q

    def edge(inside, outside):
        """Bisect between a point of A and a point beyond it; return the last point found in A."""
        for _ in range(200):
            m = (inside + outside) / 2
            inside, outside = (m, outside) if inA(m) else (inside, m)
        return inside

    mid = (p + q) / 2
    sup, inf = round(edge(mid, q + 10), 9), round(edge(mid, p - 10), 9)
    return (inA(inf), inA(sup))
