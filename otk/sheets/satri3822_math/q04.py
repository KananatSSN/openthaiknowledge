"""ข้อ 4 — 54/19 = 2 + 16/19, 19/16 = 1 + 3/16, 16/3 = 5 + 1/3: x = 1, y = 5, z = 3 and x + y − z = 3.

The answer is x + y − z. ``check`` searches x, y, z."""

from fractions import Fraction

PARAMS = {'p': 19, 'q': 54}
ANSWER = 3
VARIANTS = [{'p': 23, 'q': 54}, {'p': 13, 'q': 30}, {'p': 7, 'q': 17}]
NOTE = 'Variants are fractions whose expansion after the 2 has three terms.'


def solve(p=19, q=54):
    t = 1 / (Fraction(q, p) - 2)
    terms = []
    while True:
        a = t.numerator // t.denominator
        terms.append(a)
        if t == a:
            break
        t = 1 / (t - a)
    if len(terms) == 2:
        terms = [terms[0], terms[1] - 1, 1]          # y + 1/1 with the last term split
    if len(terms) != 3:
        return None
    x, y, z = terms
    return x + y - z


def check(p=19, q=54):
    out = set()
    for x in range(1, 40):
        for y in range(1, 40):
            for z in range(1, 40):
                if 1 / (2 + 1 / (x + 1 / (y + Fraction(1, z)))) == Fraction(p, q):
                    out.add(x + y - z)
    return out.pop() if len(out) == 1 else (tuple(sorted(out)) if out else None)
