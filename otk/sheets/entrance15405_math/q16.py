"""ข้อ 16 — 2 and 4 both come twice, so there are two modes, and no single option gives them.

``check`` counts."""
PARAMS = {'x': (1, 2, 2, 4, 4, 5, 6)}
ANSWER = '5'
VARIANTS = [{'x': (1, 2, 4, 4, 5, 6)}]


def solve(x=(1, 2, 2, 4, 4, 5, 6)):
    top = max(x.count(v) for v in x)
    m = sorted({v for v in x if x.count(v) == top})
    return {1: '1', 2: '2', 4: '3', 5: '4'}[m[0]] if len(m) == 1 else '5'


def check(x=(1, 2, 2, 4, 4, 5, 6)):
    f = {}
    for v in x:
        f[v] = f.get(v, 0) + 1
    best = [i for i, v in enumerate((1, 2, 4, 5), 1) if all(f[v] > n for w, n in f.items() if w != v)]
    return str(best[0]) if best else '5'
