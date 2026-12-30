"""ข้อ 3 — (A − B) ∪ (B − A) = {{1}, {2, 3}, {4, 5, 6}, 1, …, 6}, and C removes 1 to 6: three elements.

``check`` uses the numbers up to a bound; n is the bound of the numbers listed in C one by one."""
PARAMS = {'n': 6}
ANSWER = 3
VARIANTS = [{'n': 4}]


def solve(n=6):
    return 3 + 6 - n


def check(n=6):
    counts = set()
    for top in (20, 50):
        A = {frozenset([1]), frozenset([2, 3]), frozenset([4, 5, 6]), *range(7, top)}
        B, C = set(range(1, top)), {*range(1, n + 1), frozenset(range(7, top))}
        counts.add(len(((A - B) | (B - A)) - C))
    assert len(counts) == 1
    return counts.pop()
