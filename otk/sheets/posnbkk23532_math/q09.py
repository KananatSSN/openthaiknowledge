"""ข้อ 9 — the ratios change exactly when the two moved balls differ in colour: (3/5)(3/6) + (2/5)(2/6) = 13/30.

The answer is the probability for box 1 (r₁, b₁) and box 2 (r₂, b₂). ``check`` lists every pair of draws and compares ratios."""

from fractions import Fraction

PARAMS = {'box1': (3, 2), 'box2': (2, 3)}
ANSWER = 0.43333333333333335
VARIANTS = [{'box1': (4, 2)}, {'box2': (1, 4)}, {'box1': (2, 5), 'box2': (3, 3)}]
NOTE = 'Every draw is equally likely within its step: box 1 has the same size each time and box 2 has one more ball.'


def solve(box1=(3, 2), box2=(2, 3)):
    r1, b1 = box1
    r2, b2 = box2
    n1, n2 = r1 + b1, r2 + b2 + 1
    v = Fraction(r1, n1) * Fraction(b2, n2) + Fraction(b1, n1) * Fraction(r2, n2)
    return int(v) if v.denominator == 1 else float(v)


def check(box1=(3, 2), box2=(2, 3)):
    tot = good = 0
    b1 = ["R"] * box1[0] + ["B"] * box1[1]
    for i, x in enumerate(b1):
        b2 = ["R"] * box2[0] + ["B"] * box2[1] + [x]
        for y in b2:
            tot += 1
            nb1 = b1[:i] + b1[i + 1:] + [y]
            nb2 = list(b2)
            nb2.remove(y)
            same = Fraction(nb1.count("R"), max(nb1.count("B"), 1)) == Fraction(box1[0], max(box1[1], 1)) and nb1.count("B") == box1[1]
            good += not same
    v = Fraction(good, tot) * Fraction(len(b1) * (sum(box2) + 1), len(b1) * (sum(box2) + 1))
    return int(v) if v.denominator == 1 else float(v)
