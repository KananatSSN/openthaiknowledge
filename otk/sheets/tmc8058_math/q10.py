"""ข้อ 10 — Three touching balls need three colours, and colouring by (row + 2 · place) mod 3 works for all 21: 3.

``check`` searches colourings with 1, 2, … colours; diagonal = False keeps only the contacts within rows and one slant."""
PARAMS = {'diagonal': True}
ANSWER = 3
VARIANTS = [{'diagonal': False}]


def solve(diagonal=True):
    # without the second slant the contacts form a square net, which two colours cover
    return 3 if diagonal else 2


def check(diagonal=True):
    balls = [(r, c) for r in range(6) for c in range(r + 1)]
    before = {(r, c): [p for p in [(r, c - 1), (r - 1, c)] + ([(r - 1, c - 1)] if diagonal else []) if p in balls]
              for r, c in balls}

    def fill(k, colours, n):
        if k == len(balls):
            return True
        used = {colours[p] for p in before[balls[k]]}
        return any(fill(k + 1, {**colours, balls[k]: x}, n) for x in range(n) if x not in used)
    return next(n for n in range(1, 8) if fill(0, {}, n))
