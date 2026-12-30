"""ข้อ 11 — Opposite sides are equal. The answer is the option number.

``check`` tests an example; o lists the statements."""
PARAMS = {'o': ('next sides', 'angles', 'diagonals', 'opposite sides', 'opposite angles')}
ANSWER = 4
VARIANTS = [{'o': ('opposite sides', 'next sides', 'angles', 'diagonals', 'opposite angles')}]


def solve(o=('next sides', 'angles', 'diagonals', 'opposite sides', 'opposite angles')):
    always = ('opposite sides',)
    return next(k for k, x in enumerate(o, 1) if x in always)


def check(o=('next sides', 'angles', 'diagonals', 'opposite sides', 'opposite angles')):
    a, b, c, d = 0, 5, 7 + 3j, 2 + 3j
    corner = lambda p, u, v: ((u - p) * (v - p).conjugate()).real / abs(u - p) / abs(v - p)
    true = {'next sides': abs(a - b) == abs(b - c), 'angles': corner(a, b, d) == corner(b, a, c), 'diagonals': abs(a - c) == abs(b - d),
            'opposite sides': abs(a - b) == abs(c - d) and abs(b - c) == abs(d - a), 'opposite angles': abs(corner(a, b, d) + corner(c, b, d)) < 1e-9}
    fit = [k for k, x in enumerate(o, 1) if true[x]]
    return fit[0] if len(fit) == 1 else None

