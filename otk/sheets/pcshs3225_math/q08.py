"""ข้อ 1.8 — staircase n uses n(n + 1) + 2n matches, so step n → n + 1 adds 2n + 4 = 128: n = 62, whose perimeter is 4n = 248.

The answer is the perimeter of stage x. ``check`` builds the staircases' edges and boundaries."""

PARAMS = {'diff': 128}
ANSWER = 248
VARIANTS = [{'diff': 20}, {'diff': 50}, {'diff': 100}]


def solve(diff=128):
    n = (diff - 4) // 2
    assert 2 * n + 4 == diff
    return 4 * n


def check(diff=128):
    def cells(n):
        return {(c, r) for r in range(n) for c in range(n - r)}
    def edges(cs):
        out = set()
        for c, r in cs:
            out |= {((c, r), (c + 1, r)), ((c, r + 1), (c + 1, r + 1)), ((c, r), (c, r + 1)), ((c + 1, r), (c + 1, r + 1))}
        return out
    def perim(cs):
        cnt = {}
        for c, r in cs:
            for e in (((c, r), (c + 1, r)), ((c, r + 1), (c + 1, r + 1)), ((c, r), (c, r + 1)), ((c + 1, r), (c + 1, r + 1))):
                cnt[e] = cnt.get(e, 0) + 1
        return sum(1 for v in cnt.values() if v == 1)
    for n in range(1, 500):
        if len(edges(cells(n + 1))) - len(edges(cells(n))) == diff:
            return perim(cells(n))
    return None
