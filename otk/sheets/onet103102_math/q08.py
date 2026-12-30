"""ข้อ 8 — There are as many green as black balls. The answer is the option number.

``check`` draws every ball once; black is the number of black balls."""
PARAMS = {'black': 6}
ANSWER = 4
VARIANTS = [{'black': 7}]


def solve(black=6):
    return 4 if black == 6 else None


def check(black=6):
    box = ['r'] * 5 + ['g'] * 6 + ['b'] * 8 + ['k'] * black
    n = {c: sum(x == c for x in box) for c in 'rgbk'}
    ok = (len(set(n.values())) == 1, n['r'] == 0, n['b'] == len(box), n['g'] == n['k'])
    return next((k for k, w in enumerate(ok, 1) if w), None)

