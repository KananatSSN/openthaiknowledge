"""ข้อ 15 — the 101 odd terms average a₁₀₁ = 303/101 = 3, and so do the 100 even ones: 300.

There are n terms (n odd) and the odd-numbered ones add to ``odd``. ``check`` adds the terms of several sequences."""
from fractions import Fraction

PARAMS = {'n': 201, 'odd': 303}
ANSWER = 300
VARIANTS = [{'n': 5}, {'odd': 101}, {'n': 31, 'odd': -48}]


def solve(n, odd):
    return Fraction(odd * (n - 1), n + 1)


def check(n, odd):
    out = set()
    for d in (0, 1, Fraction(-3, 2)):
        shape = [k * d for k in range(n)]
        first = (odd - sum(shape[::2])) / Fraction(len(shape[::2]))
        out.add(sum(first + s for s in shape[1::2]))
    return out.pop() if len(out) == 1 else None
