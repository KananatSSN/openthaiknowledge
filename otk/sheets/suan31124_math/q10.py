"""ข้อ 10 — A = 7² = 49 and B = 60; a kite with sides 8, 8, 6, 6 has area at most 8 × 6 = 48 (a right angle between them), so
C < A < B (option 2).

The answer is the option. ``check`` tries every kite angle."""

from fractions import Fraction

PARAMS = {'perim': 28, 'rect': (5, 12), 'long': 8}
ANSWER = 2
VARIANTS = [{'rect': (5, 9)}, {'long': 10}, {'perim': 32}]
NOTE = 'C is not fixed by the data, but even its largest value (48) is below A.'


def solve(perim=28, rect=(5, 12), long=8):
    A = Fraction(perim, 4) ** 2
    B = rect[0] * rect[1]
    short = Fraction(perim, 2) - long
    C = long * short                                  # the largest possible kite
    order = tuple(sorted("ABC", key=lambda n: -{"A": A, "B": B, "C": C}[n]))
    opts = [("C", "A", "B"), ("B", "A", "C"), ("C", "B", "A"), ("B", "C", "A")]
    return opts.index(order) + 1 if order in opts else 0


def check(perim=28, rect=(5, 12), long=8):
    import math
    A = (perim / 4) ** 2
    B = rect[0] * rect[1]
    short = perim / 2 - long
    C = max(long * short * math.sin(math.radians(t / 10)) for t in range(1, 1800))
    v = {"A": A, "B": B, "C": C}
    order = tuple(sorted(v, key=lambda n: -v[n]))
    opts = [("C", "A", "B"), ("B", "A", "C"), ("C", "B", "A"), ("B", "C", "A")]
    return opts.index(order) + 1 if order in opts else 0
