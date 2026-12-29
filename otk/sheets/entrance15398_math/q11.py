"""ข้อ 11 — f ∘ f⁻¹ lives on the range of f and f⁻¹ ∘ f on its domain. B may be infinite, x² is 1–1 for x ≥ 0, e^|x| is not.

``check`` uses small sets and a grid."""
from math import exp

PARAMS = {'onto': False}                        # f is onto B in statement 1
ANSWER = '2'
VARIANTS = [{'onto': True}]


def solve(onto=False):
    return '1, 2' if onto else '2'


def check(onto=False):
    sizes = [n for n in range(3, 200) if not onto or len({0, 1, 2}) == n]           # A has 3 members, B has n
    one = max(sizes) < 199                      # a bound on B exists
    f = {1: 2, 2: 5}
    inv = {v: k for k, v in f.items()}
    two = {y: f[inv[y]] for y in inv} != {x: inv[f[x]] for x in f}
    X = [k / 4 for k in range(41)]
    three = len({x * x for x in X}) < len(X)
    S = [k / 4 for k in range(-20, 21)]
    four = len({exp(abs(x)) for x in S}) == len(S)
    return ', '.join(str(i) for i, v in enumerate((one, two, three, four), 1) if v)
