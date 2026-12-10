"""ข้อ 5 — f = a on (0, 1), b on (1, 2), c at x = 1 ((a, b, c) = (1, 2, 3)): U(P) − L(P) ≤ 2(c − min) ‖P‖ + … → 0, so f is integrable on
[0, 2] with ∫ f = a + b = 3 (the values at 0, 1 and 2 do not matter).

A "show that" item (plus a graph); the answer records ∫₀² f. ``solve`` adds the step heights; ``check`` forms the upper and lower
Darboux sums for n = 10⁵ equal parts (the endpoints 0 and 2 take the values of their open pieces), confirms they agree to 10⁻³ and
returns the upper sum.
"""

PARAMS = {"v": (1.0, 2.0, 3.0)}
ANSWER = 3.0
VARIANTS = [{"v": (0.0, 5.0, -1.0)}, {"v": (2.0, 2.0, 7.0)}, {"v": (-1.0, 4.0, 4.0)}]
TOL = 1e-3
NOTE = "A 'show that' item with a graph to draw; recorded as the value of the integral."


def solve(v=(1.0, 2.0, 3.0)):
    return v[0] + v[1]


def check(v=(1.0, 2.0, 3.0)):
    a, b, c = v
    n = 100000

    def values(lo, hi):
        out = []
        if lo < 1:
            out.append(a)
        if hi > 1:
            out.append(b)
        if lo <= 1 <= hi:
            out.append(c)
        return out

    U = L = 0.0
    for j in range(n):
        lo, hi = 2 * j / n, 2 * (j + 1) / n
        vals = values(lo, hi)
        U += max(vals) * (hi - lo)
        L += min(vals) * (hi - lo)
    return U if abs(U - L) < 1e-3 else None
