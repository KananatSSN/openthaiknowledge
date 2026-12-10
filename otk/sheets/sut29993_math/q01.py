"""ข้อ 1 — กราฟของ y = u − 1/(x + s) (s = 1, u = 1) เกิดจาก y = 1/x อย่างไร.

Each option is a sequence of moves on y = σ/(x + h) + k. Option 1 (reflect, up u) gives (h, σ, k) = (0, −1, u);
option 3 (left s, up u) gives (s, 1, u); option 4 (left s, reflect, up u) gives (s, −1, u), the target.
Option 2 is "(1) and (4)", option 5 "all". The answer is the tuple of correct options: (4,).
``check`` compares the options' functions with the target at sample points.
"""

PARAMS = {"s": 1.0, "u": 1.0}
ANSWER = (4,)
VARIANTS = [{"s": 2.0}, {"u": -1.0}, {"s": 0.5, "u": 3.0}]
MOVES = {1: [("reflect",), ("up", "u")], 3: [("left", "s"), ("up", "u")], 4: [("left", "s"), ("reflect",), ("up", "u")]}


def _apply(moves, s, u):
    h, sigma, k = 0.0, 1.0, 0.0
    for move in moves:
        if move[0] == "left":
            h += s
        elif move[0] == "reflect":
            sigma, k = -sigma, -k
        else:
            k += u
    return (h, sigma, k)


def _combine(simple):
    out = list(simple)
    if 1 in simple and 4 in simple:
        out.append(2)
    if all(o in simple for o in (1, 3, 4)):
        out.append(5)
    return tuple(sorted(out))


def solve(s=1.0, u=1.0):
    return _combine([o for o, m in MOVES.items() if _apply(m, s, u) == (s, -1.0, u)])


def check(s=1.0, u=1.0):
    def run(moves, x):
        y = None
        shift = 0.0
        for move in moves:
            if move[0] == "left":
                shift += s
        y = 1 / (x + shift)
        for move in moves:
            if move[0] == "reflect":
                y = -y
            elif move[0] == "up":
                y += u
        return y

    xs = [0.3, 1.7, 2.9, -5.2]
    target = [u - 1 / (x + s) for x in xs]
    return _combine([o for o, m in MOVES.items() if all(abs(run(m, x) - t) < 1e-12 for x, t in zip(xs, target))])
