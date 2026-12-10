"""ข้อ 14 — the boxes end as they began when the returned ball matches the moved one: ⅔·2/4 + ⅓·3/4 = 7/12.

The answer is the probability. ``check`` enumerates both draws."""

from fractions import Fraction

PARAMS = {'box1': (2, 1), 'box2': (1, 2)}
ANSWER = 7 / 12
VARIANTS = [{'box1': (3, 1)}, {'box2': (2, 2)}, {'box1': (1, 1), 'box2': (1, 3)}]
TOL = 1e-12


def solve(box1=(2, 1), box2=(1, 2)):
    b1, w1 = box1
    b2, w2 = box2
    n1, n2 = b1 + w1, b2 + w2 + 1
    v = Fraction(b1, n1) * Fraction(b2 + 1, n2) + Fraction(w1, n1) * Fraction(w2 + 1, n2)
    return float(v)


def check(box1=(2, 1), box2=(1, 2)):
    one = ["B"] * box1[0] + ["W"] * box1[1]
    ok = tot = 0
    for i, m in enumerate(one):
        two = ["B"] * box2[0] + ["W"] * box2[1] + [m]
        for back in two:
            tot += 1
            ok += back == m
    return ok / tot
