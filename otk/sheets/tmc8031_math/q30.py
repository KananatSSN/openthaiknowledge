"""ข้อ 30 — The coefficient of f(n) is n + … + 10: 55, 54, 52, 49, 45, 40, 34, 27, 19, 10; only 34 + 19 + 10 = 63, so the sum of squares is 3.

``check`` counts all solutions step by step; s is the 63."""
PARAMS = {'s': 63}
ANSWER = 3
VARIANTS = [{'s': 38}]


def solve(s=63):
    c = [55 - n * (n - 1) // 2 for n in range(1, 11)]
    found = {sum(v * v for v in pick) for pick in _picks(c, s)}
    assert len(found) == 1
    return found.pop()


def _picks(c, s):
    if not c:
        return [()] if s == 0 else []
    return [(k, *rest) for k in range(s // c[0] + 1) for rest in _picks(c[1:], s - k * c[0])]


def check(s=63):
    # reachable[total] = set of sums of squares, adding one coefficient after another
    reach = {0: {0}}
    for n in range(1, 11):
        coef = sum(range(n, 11))
        new = {}
        for total, squares in reach.items():
            for k in range((s - total) // coef + 1):
                new.setdefault(total + k * coef, set()).update(q + k * k for q in squares)
        reach = new
    assert len(reach[s]) == 1
    return reach[s].pop()
