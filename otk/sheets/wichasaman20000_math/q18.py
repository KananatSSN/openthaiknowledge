"""ข้อ 18 — the graph of r₁ falls through (0, 1) towards the x-axis on the right: it is y = 2^(−x), the mirror of y = 2ˣ in
the y-axis, i.e. {(−x, y) | (x, y) ∈ r} (option 2).

The answer is the option whose relation passes the figure's points (0, 1) and (1, 1/2) — the second read
as y = 2^(−x). ``solve`` maps two points of r through each option; ``check`` maps many points and tests
them against the exponential curve through the two given points."""

from fractions import Fraction

OPTIONS = {1: lambda x, y: (x, -y), 2: lambda x, y: (-x, y), 3: lambda x, y: (-x, -y),
           4: lambda x, y: (x / 2, y), 5: lambda x, y: (x / 2, -y)}
PARAMS = {'p0': (0, 1), 'p1': (1, Fraction(1, 2))}
ANSWER = 2
VARIANTS = [{'p0': (0, -1), 'p1': (1, -2)}, {'p0': (0, 1), 'p1': (1, 4)}, {'p0': (0, -1), 'p1': (1, Fraction(-1, 2))}]


def solve(p0=(0, 1), p1=(1, Fraction(1, 2))):
    def through(opt, point):
        # some point (x, 2ˣ) of r, x a whole number, maps onto the given point
        return any(OPTIONS[opt](Fraction(x), Fraction(2) ** x) == (point[0], point[1]) for x in range(-8, 9))
    hits = [o for o in OPTIONS if through(o, p0) and through(o, p1)]
    return hits[0] if len(hits) == 1 else None


def check(p0=(0, 1), p1=(1, Fraction(1, 2))):
    s, b = p0[1], Fraction(p1[1]) / p0[1]             # target y = s·bˣ
    hits = []
    for o, f in OPTIONS.items():
        pts = [f(x / 4, 2 ** (x / 4)) for x in range(-20, 21)]
        if all(abs(Y - float(s) * float(b) ** X) < 1e-9 for X, Y in pts):
            hits.append(o)
    return hits[0] if len(hits) == 1 else None
