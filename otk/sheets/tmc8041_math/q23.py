"""ข้อ 23 — f ∘ g is not defined at 2, since g(2) = 5 is outside the domain of f: the first statement is wrong.

``check`` builds the compositions; last is f(4)."""
PARAMS = {'last': 5}
ANSWER = 'ก'
VARIANTS = [{'last': 1}]


def solve(last=5):
    # f(4) = 1 is outside the domain of g, and 2 is then missing from nothing but R(g ∘ f) = {5, 4, 2}
    return 'ก' if last == 5 else 'ก, ข, ค, ง'


def check(last=5):
    f, g = {1: 2, 2: 3, 3: 4, 4: last}, {2: 5, 3: 4, 4: 2, 5: 1}

    def after(p, q):
        return {x: p[y] for x, y in q.items() if y in p}
    good = (after(f, g).keys() == g.keys(), after(g, f).keys() == f.keys(), set(after(g, g).values()) <= set(after(g, f).values()),
            after(f, f).get(3) == 5, after(g, g).get(3) == 2)
    return ', '.join(k for k, ok in zip('กขคงจ', good) if not ok)
