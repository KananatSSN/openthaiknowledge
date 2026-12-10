"""Shared tools for the Mathematical Analysis papers: rational functions given by coefficient tuples (highest power first), their limits
by degree and sign analysis (``solve`` side), and the same limits read off numerically far out or close in (``check`` side)."""

from fractions import Fraction

INF, NINF = "+inf", "-inf"


def poly(c, x):
    out = 0
    for a in c:
        out = out * x + a
    return out


def _trim(c):
    c = list(c)
    while len(c) > 1 and c[0] == 0:
        c.pop(0)
    return c


def limit_at_infinity(num, den):
    """lim (n → ∞) num(n)/den(n) by comparing degrees."""
    num, den = _trim(num), _trim(den)
    dn, dd = len(num) - 1, len(den) - 1
    if dn < dd:
        return 0.0
    if dn == dd:
        return float(Fraction(num[0]) / Fraction(den[0]))
    return INF if num[0] * den[0] > 0 else NINF


def limit_at_point(num, den, x0, side=0):
    """lim (x → x0, from side −1, +1 or both 0) num(x)/den(x), assuming num(x0) ≠ 0 when den(x0) = 0 (a pole)."""
    x0 = Fraction(x0)
    d = poly(den, x0)
    if d != 0:
        return float(poly(num, x0) / d)
    # sign of den just to the given side: differentiate until a nonzero derivative
    k, c = 0, list(den)
    while poly(c, x0) == 0:
        n = len(c) - 1
        c = [a * (n - i) for i, a in enumerate(c[:-1])]
        k += 1
    s = (1 if poly(c, x0) > 0 else -1) * (side ** k if side else 1)
    if side == 0 and k % 2:
        return None
    s *= 1 if poly(num, x0) > 0 else -1
    return INF if s > 0 else NINF


def classify(values, big=1e6):
    """Read a limit off values taken further and further out: ±inf if they blow up with one sign, else the last, rounded."""
    last = values[-1]
    if abs(last) > big and abs(values[-1]) > abs(values[0]):
        return INF if last > 0 else NINF
    return round(last, 6)


def numeric_at_infinity(f):
    return classify([f(10.0 ** k) for k in (6, 8, 10)])


def numeric_at_point(f, x0, side=0):
    if side == 0:
        lo, hi = numeric_at_point(f, x0, -1), numeric_at_point(f, x0, 1)
        return lo if lo == hi else None
    return classify([f(x0 + side * 10.0 ** -k) for k in (7, 9, 11)])
