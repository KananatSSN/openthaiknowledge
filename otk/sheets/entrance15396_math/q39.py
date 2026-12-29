"""ข้อ 39 — Adding b moves every number alike: spread and range stay, and the three averages move together.

``check`` moves lists of numbers."""
PARAMS = {'m': 1}                               # yᵢ = m·xᵢ + b
ANSWER = '(1), (2), (3)'
VARIANTS = [{'m': 2}]


def solve(m=1):
    return '(1), (2), (3)' if abs(m) == 1 else '(2)'


def check(m=1):
    def mean(v):
        return sum(v) / len(v)

    def var(v):
        return sum((x - mean(v)) ** 2 for x in v) / len(v)

    def alike(v):
        w = sorted(v)
        modes = [x for x in set(v) if v.count(x) == max(v.count(y) for y in v)]
        return len(modes) == 1 and mean(v) == modes[0] == w[len(w) // 2]
    X = ([1, 2, 3, 3, 3, 4, 5], [0, 4, 4, 4, 8], [1, 1, 5, 9, 2])
    P = [(x, [m * v + b for v in x]) for x in X for b in (-3, 2, 10)]
    t = (all(abs(var(x) - var(y)) < 1e-9 for x, y in P), all(alike(y) for x, y in P if alike(x)),
         all(max(x) - min(x) == max(y) - min(y) for x, y in P))
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v)
