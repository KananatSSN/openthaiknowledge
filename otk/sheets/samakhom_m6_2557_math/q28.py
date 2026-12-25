"""ข้อ 28 — x − y < δ holds whenever x ≤ y, however far apart, so |f(x) − f(y)| < ε for all pairs: f is constant.

``gap`` is the printed x − y; |x − y| would allow every uniformly continuous f. The answer says which of f = 7, f = x and f = x² fit.
``check`` looks for pairs that break the rule for every δ."""
PARAMS = {'gap': 'x-y'}
ANSWER = (True, False, False)
VARIANTS = [{'gap': 'y-x'}, {'gap': '|x-y|'}, {'gap': '|x-y|/2'}]


def solve(gap):
    return True, '|' in gap, False


def check(gap):
    size = {'x-y': lambda x, y: x - y, 'y-x': lambda x, y: y - x, '|x-y|': lambda x, y: abs(x - y),
            '|x-y|/2': lambda x, y: abs(x - y) / 2}[gap]
    out = []
    for f in (lambda x: 7, lambda x: x, lambda x: x * x):
        works = False
        for k in range(8):                                # ε = 1 and δ = 2⁻ᵏ
            d = 2.0 ** -k
            X = [s * 2.0 ** j for j in range(-3, 20) for s in (1, -1)]
            pairs = [(x, x + t) for x in X for t in (d / 2, -d / 2, 100, -100)]
            works |= all(abs(f(x) - f(y)) < 1 for x, y in pairs if size(x, y) < d)
        out.append(works)
    return tuple(out)
