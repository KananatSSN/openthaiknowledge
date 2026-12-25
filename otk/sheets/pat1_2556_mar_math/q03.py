"""ข้อ 3 — P(x) holds for x < −6 or x > −2/3. Q(x) holds for every x (for x < 1 the right side is negative). The implication is false
when no x of the universe satisfies P: (−5, −1).

``k`` is the 2 of |…| < 2. The answer lists the choices that make it false. ``check`` samples each interval."""
from fractions import Fraction

PARAMS = {'k': 2}
ANSWER = (2,)
VARIANTS = [{'k': 5}, {'k': 3}, {'k': Fraction(1, 2)}]
CHOICES = ((-100, -4), (-5, -1), (-3, 2), (-1, 100))        # ±100 stands for no end


def solve(k):
    # |x − 2| < k|x + 2| changes at these two points
    p, q = sorted((Fraction(2 * (1 + k), 1 - k), Fraction(2 * (1 - k), 1 + k)))
    out = []
    for i, (a, b) in enumerate(CHOICES, 1):
        none = (p <= a and b <= q) if k > 1 else (b <= p or q <= a)
        if none:
            out.append(i)
    return tuple(out)


def check(k):
    out = []
    for i, (a, b) in enumerate(CHOICES, 1):
        xs = [a + Fraction(j, 30) for j in range(1, (b - a) * 30)]
        some_p = any(x != -2 and abs((x - 2) / (x + 2)) < k for x in xs)
        if all(abs(2 * x + 1) > x - 1 for x in xs) and not some_p:
            out.append(i)
    return tuple(out)
