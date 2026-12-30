"""ข้อ 17 — Room A has the mode 13, so b = 13; then the median of B is 14 and a = 14: 27.

``check`` tries all scores up to 30; k is added to every printed score."""
PARAMS = {'k': 0}
ANSWER = 27
VARIANTS = [{'k': 2}]


def solve(k=0):
    # b is the mode of A, and then the middle of B is also the median of A, which is a
    b = 13 + k
    return b + sorted((11 + k, b, 13 + k, 14 + k, 16 + k, 18 + k, 20 + k))[3]


def check(k=0):
    def modes(v):
        top = max(v.count(x) for x in v)
        return {x for x in v if v.count(x) == top} if top > 1 else set()
    found = set()
    for a in range(31):
        for b in range(31):
            u, w = [v + k for v in (17, 19, 12, 13, 15, 13)] + [a], [v + k for v in (11, 16, 13, 20, 18, 14)] + [b]
            if modes(u) == modes(w) and sorted(u)[3] == sorted(w)[3]:
                found.add(a + b)
    return found.pop() if len(found) == 1 else tuple(sorted(found))

