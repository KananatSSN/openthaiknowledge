"""ข้อ 25 — f⁻¹ ∘ f is the identity on A. Its value 2 is not in B; f(f(4)) = f(5) has no value; f ∘ f⁻¹ is the identity on B, and 5 is not in A.

``check`` builds the composites."""
PARAMS = {'f': (1, 3, 4, 5)}                    # the values at 1, 2, 3, 4
ANSWER = '3'
VARIANTS = [{'f': (3, 4, 1, 1)}]


def solve(f=(1, 3, 4, 5)):
    return '3' if len(set(f)) == 4 else '2'


def check(f=(1, 3, 4, 5)):
    A, B = {1, 2, 3, 4}, {1, 3, 4, 5}
    F = set(zip((1, 2, 3, 4), f))
    G = {(y, x) for x, y in F}

    def after(p, q):                            # p ∘ q
        return {(x, z) for x, y in q for w, z in p if w == y}

    def function(r, X, Y):
        return sorted(x for x, y in r) == sorted(X) and all(y in Y for x, y in r)
    t = (function(after(G, F), A, B), function(after(F, F), A, A), function(after(G, F), A, A), function(after(F, G), B, A))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or '5'
