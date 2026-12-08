"""ข้อ 22 — f(x) = |x − c| บน [lo, hi] (c = 4, [0, 8]).

Options: 1 Rolle's hypotheses hold; 2 the MVT's hypotheses hold; 3 f′(c) = 0; 4 the MVT's hypotheses fail
but its conclusion holds; 5 none. With c inside the interval f is not differentiable at c, the mean slope is
0 and f′ = ±1 elsewhere, so only option 5 is true. The answer is the tuple of true options: (5,).
``check`` tests differentiability and the conclusion numerically on a grid.
"""

PARAMS = {"c": 4.0, "lo": 0.0, "hi": 8.0}
ANSWER = (5,)
VARIANTS = [{"c": -1.0}, {"hi": 6.0}, {"c": 9.0, "hi": 10.0}]


def solve(c=4.0, lo=0.0, hi=8.0):
    diff = not (lo < c < hi)
    f_lo, f_hi = abs(lo - c), abs(hi - c)
    slope = (f_hi - f_lo) / (hi - lo)
    conclusion = abs(abs(slope) - 1) < 1e-12  # f′ = ±1 wherever it exists
    out = []
    if diff and f_lo == f_hi:
        out.append(1)
    if diff:
        out.append(2)
    if not diff and conclusion:
        out.append(4)
    return tuple(out) or (5,)


def check(c=4.0, lo=0.0, hi=8.0):
    n = 997
    xs = [lo + (hi - lo) * (k + 0.5) / n for k in range(n)]
    h = 1e-7

    def f(x):
        return abs(x - c)

    def corner(x):
        return abs((f(x + h) - f(x)) - (f(x) - f(x - h))) > 1e-9

    # a corner between grid points shows as a change of slope from one cell to the next
    slopes = [(f(x + h) - f(x - h)) / (2 * h) for x in xs]
    diff = not any(corner(x) for x in xs) and all(abs(s1 - s2) < 1e-6 for s1, s2 in zip(slopes, slopes[1:]))
    slope = (f(hi) - f(lo)) / (hi - lo)
    conclusion = any(not corner(x) and abs((f(x + h) - f(x - h)) / (2 * h) - slope) < 1e-6 for x in xs)
    out = []
    if diff and abs(f(lo) - f(hi)) < 1e-12:
        out.append(1)
    if diff:
        out.append(2)
    if not diff and conclusion:
        out.append(4)
    return tuple(out) or (5,)
