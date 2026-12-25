"""ข้อ 4 — √(x² − 6x + 9) = |x − 3|, so A = [−1, 7] and A′ is |3 − x| > 4: choice 1.

The 4 is ``c``; the choices stay as printed. The answer lists the right ones. ``check`` tests a grid of points."""
PARAMS = {'c': 4}
ANSWER = (1,)
VARIANTS = [{'c': 3}, {'c': 1}, {'c': 5}]


def solve(c):
    lo, hi = 3 - c, 3 + c
    # A′ is never inside (−1, ∞), and A has a left end, so 2 and 3 fail
    return tuple(i for i, r in enumerate((c == 4, False, False, lo > -2 and hi < 5), 1) if r)


def check(c):
    U = [k / 20 for k in range(-400, 401)]
    A = {x for x in U if (x * x - 6 * x + 9) ** 0.5 <= c + 1e-9}
    out = set(U) - A
    right = (out == {x for x in U if abs(3 - x) > 4 + 1e-9}, all(x > -1 for x in out), A == {x for x in U if x <= 7},
             all(abs(2 * x - 3) < 7 for x in A))
    return tuple(i for i, r in enumerate(right, 1) if r)
