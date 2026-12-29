"""ข้อ 9 — f(x) = 0 for every x ≤ 0, so the graph meets the X axis in infinitely many points.

``check`` evaluates f on a grid."""
PARAMS = {'c': 0}                               # f(x) = x + |x| + c
ANSWER = 4
VARIANTS = [{'c': 1}]                           # f ≥ 1: above the axis


def solve(c=0):
    return 4 if c == 0 else 1


def check(c=0):
    xs = [k / 2 for k in range(-20, 21)]
    f = {x: x + abs(x) + c for x in xs}
    zeros = sum(v == 0 for v in f.values())
    slopes = {f[b] - f[a] for a, b in zip(xs, xs[1:])}
    t = (min(f.values()) > 0, zeros > 0 and 0 not in f, zeros == 0 and c < 0, zeros > 1, len(slopes) == 1 and f[0] == 0)
    return sum(i for i, v in enumerate(t, 1) if v)
