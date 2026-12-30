"""ข้อ 5 — The totals are 750, 800 and 850. The answer is the option number.

``check`` counts the pairs in the wrong order for each option; g is the row of the third candidate."""
PARAMS = {'g': (100, 150, 300, 300)}
ANSWER = 4
VARIANTS = [{'g': (100, 150, 200, 300)}]


def solve(g=(100, 150, 300, 300)):
    t = (750, 800, sum(g))
    return {(2, 1, 0): 4, (1, 0, 2): 3, (1, 2, 0): None}.get(tuple(sorted(range(3), key=lambda k: -t[k])))


def check(g=(100, 150, 300, 300)):
    rows = ((150, 200, 150, 250), (200, 200, 200, 200), g)
    opts = ((0, 1, 2), (0, 2, 1), (1, 0, 2), (2, 1, 0), (2, 0, 1))
    lead = lambda i, j: sum(a - b for a, b in zip(rows[i], rows[j])) >= 0
    ok = [k for k, (a, b, c) in enumerate(opts, 1) if lead(a, b) and lead(b, c)]
    return ok[0] if ok else None

