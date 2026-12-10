"""ข้อ 29 — the second box holds 9 balls after the transfer: P(red) = ⅓·1/9 = 1/27, P(black) = 2/27, P(white) = 1/3, P(yellow) = 5/9;
ค and ง hold, so two statements are true (choice 3, printed "2").

The answer is the number of true statements. ``check`` enumerates every pair of draws."""

from fractions import Fraction

PARAMS = {'box1': (2, 4), 'box2': (3, 5), 'claims': ((1, 9), (4, 9), (1, 3), (5, 9))}
ANSWER = 2
VARIANTS = [{'claims': ((1, 27), (4, 9), (1, 3), (5, 9))}, {'box1': (3, 3)}, {'box2': (4, 4), 'claims': ((1, 18), (1, 18), (4, 9), (4, 9))}]
NOTE = "The transcript's '= 3' is choice 3, whose printed value is 2."


def solve(box1=(2, 4), box2=(3, 5), claims=((1, 9), (4, 9), (1, 3), (5, 9))):
    r, b = box1
    w, y = box2
    n2 = w + y + 1
    pr = Fraction(r, r + b) / n2
    pb = Fraction(b, r + b) / n2
    pw, py = Fraction(w, n2), Fraction(y, n2)
    return sum(p == Fraction(*c) for p, c in zip((pr, pb, pw, py), claims))


def check(box1=(2, 4), box2=(3, 5), claims=((1, 9), (4, 9), (1, 3), (5, 9))):
    first = ["R"] * box1[0] + ["K"] * box1[1]
    counts = {"R": 0, "K": 0, "W": 0, "Y": 0}
    total = 0
    for f in first:
        second = ["W"] * box2[0] + ["Y"] * box2[1] + [f]
        for s in second:
            counts[s] += 1
            total += 1
    probs = [Fraction(counts[k], total) for k in "RKWY"]
    return sum(p == Fraction(*c) for p, c in zip(probs, claims))
