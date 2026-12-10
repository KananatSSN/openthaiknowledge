"""ข้อ 23 — among the divisors of 42, 1/21 + 1/14 + 1/3 = 19/42 is the only choice with a > b > c: a − b − c = 4.

The answer is a − b − c. ``solve`` fixes c and b and solves for a; ``check`` tries every triple."""

from fractions import Fraction

PARAMS = {'n': 42, 't': (19, 42)}
ANSWER = 4
VARIANTS = [{'t': (11, 14)}, {'t': (1, 2)}, {'n': 30, 't': (1, 2)}]


def solve(n=42, t=(19, 42)):
    ds = [d for d in range(1, n + 1) if n % d == 0]
    out = set()
    for c in ds:
        for b in ds:
            if b > c:
                rest = Fraction(*t) - Fraction(1, c) - Fraction(1, b)
                if rest > 0 and rest.numerator == 1 and rest.denominator in ds and rest.denominator > b:
                    out.add(rest.denominator - b - c)
    return out.pop() if len(out) == 1 else (tuple(sorted(out)) if out else None)


def check(n=42, t=(19, 42)):
    from itertools import combinations
    ds = [d for d in range(1, n + 1) if n % d == 0]
    out = {a - b - c for c, b, a in combinations(ds, 3) if Fraction(1, a) + Fraction(1, b) + Fraction(1, c) == Fraction(*t)}
    return out.pop() if len(out) == 1 else (tuple(sorted(out)) if out else None)
