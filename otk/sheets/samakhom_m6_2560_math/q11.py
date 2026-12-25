"""ข้อ 11 — 0 < 1/n but both limits are 0, so (1) is false; the first terms already keep the sums apart, so (2) is true.

``signs`` holds the signs claimed for the limits and for the sums. The answer is ((1), (2)). ``check`` tries pairs of sequences."""
PARAMS = {'signs': ('<', '<')}
ANSWER = (False, True)
VARIANTS = [{'signs': ('<=', '<')}, {'signs': ('<=', '<=')}, {'signs': ('<', '<=')}]


def solve(signs):
    return signs[0] == '<=', True


def check(signs):
    S = [lambda n: 0.0, lambda n: 0.5 ** n, lambda n: -0.5 ** n, lambda n: 0.3 ** n, lambda n: 2 * 0.5 ** n, lambda n: -0.7 ** n]
    good = [True, True]
    for f in S:
        for g in S:
            if all(f(n) < g(n) for n in range(1, 200)):
                ends = (f(400), g(400)), (sum(map(f, range(1, 200))), sum(map(g, range(1, 200))))
                for i, (p, q) in enumerate(ends):
                    same = abs(p - q) < 1e-9
                    good[i] &= p < q and not same or same and signs[i] == '<='
    return tuple(good)
