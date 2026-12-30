"""ข้อ 22 — a₂ − a₁ = d and the two values differ by d² = 289, so d = 17, a₁ = 7, and the term with index 31 is 7 + 30 · 17 = 517.

``check`` searches all whole a₁ and d; second is the 398."""
PARAMS = {'second': 398}
ANSWER = 517
VARIANTS = [{'second': 230}]


def solve(second=398):
    d = round((second - 109) ** 0.5)
    a = (109 + d) // (1 + d)
    return a + (2 * a + d - 1) * d


def check(second=398):
    found = []
    for a in range(1, 110):
        for d in range(0, 110):
            def term(n, a=a, d=d):
                return a + (n - 1) * d
            if term(a) == 109 and term(a + d) == second:
                found.append(term(2 * a + d))
    assert len(found) == 1
    return found[0]
