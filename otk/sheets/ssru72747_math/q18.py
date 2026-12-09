"""ข้อ 14.1 — α ≠ (1) in S_p (p = 67) with ((2 4)α(2 4))^p = (1): a conjugate has the same order, so ∘(α) | p, and p is prime: ∘(α) = p.

The answer is ∘(α). ``check`` goes through the possible orders d (2 ≤ d ≤ p, with d | p since β^p = (1) for the conjugate β) and,
for each, builds a d-cycle, conjugates it by (2 4), and confirms (β)^p = (1); it returns the orders that work.
"""

from otk.sheets.ssru72745_math._grp import compose, cycle

PARAMS = {"p": 67}
ANSWER = 67
VARIANTS = [{"p": 5}, {"p": 7}, {"p": 13}]


def solve(p=67):
    return p


def check(p=67):
    t = cycle(p, 2, 4)
    e = tuple(range(p))
    works = []
    for d in range(2, p + 1):
        alpha = cycle(p, *range(1, d + 1))
        beta = compose(compose(t, alpha), t)
        x = e
        for _ in range(p):
            x = compose(x, beta)
        if x == e:
            works.append(d)
    return works[0] if len(works) == 1 else None
