"""ข้อ 6 — row 5 needs 4.97 − 0.33 + 5.35; column 1 gives A = 0.90, row 1 confirms it, row 3 gives B = 7.20 and column 3 confirms it:
B/A = 8.

The answer is B/A. Numbers are in hundredths; None marks A and B. ``solve`` fixes signs line by line; ``check`` tries every sign and
every pair A, B in hundredths."""

from fractions import Fraction

PARAMS = {'r1': (None, 312, 597), 'r3': (412, None, 133), 'r5': (497, 33, 535), 't': 999}
ANSWER = 8
VARIANTS = [{'r5': (497, 133, 635)}, {'r1': (None, 412, 497)}, {'r3': (412, None, 233)}]
NOTE = 'The sign under A is printed +; the one before 1.33 in row 3 is printed −.'


def solve(r1=(None, 312, 597), r3=(412, None, 133), r5=(497, 33, 535), t=999):
    from itertools import product
    sols = set()
    for s5 in product((1, -1), repeat=2):
        if r5[0] + s5[0] * r5[1] + s5[1] * r5[2] != t:
            continue
        for sA in (1, -1):                       # column 1: A + 4.12 ± 4.97
            A = t - r3[0] - sA * r5[0]
            for s1 in product((1, -1), repeat=2):
                if A <= 0 or A + s1[0] * r1[1] + s1[1] * r1[2] != t:
                    continue
                for s3 in (1, -1):               # row 3: 4.12 ± B − 1.33
                    B = (t - r3[0] + r3[2]) * s3
                    for sc in product((1, -1), repeat=2):
                        if B > 0 and r1[1] + sc[0] * B + sc[1] * r5[1] == t:
                            sols.add(Fraction(B, A))
    v = sols.pop() if len(sols) == 1 else None
    return v if v is None else (int(v) if v.denominator == 1 else float(v))


def check(r1=(None, 312, 597), r3=(412, None, 133), r5=(497, 33, 535), t=999):
    from itertools import product
    sols = set()
    signs = list(product((1, -1), repeat=2))
    for A in range(1, 2000):
        for B in range(1, 2000):
            rows = [(A, r1[1], r1[2]), (r3[0], B, -r3[2]), r5]
            def ok(line, fixed_last=False):
                if fixed_last:
                    return any(line[0] + s * line[1] + line[2] == t for s in (1, -1))
                return any(line[0] + a * line[1] + b * line[2] == t for a, b in signs)
            cols = [(A, r3[0], r5[0]), (r1[1], B, r5[1]), (r1[2], r3[2], r5[2])]
            if (ok(rows[0]) and ok(rows[1], True) and ok(rows[2]) and any(A + r3[0] + b * r5[0] == t for b in (1, -1))
                    and ok(cols[1]) and ok(cols[2])):
                sols.add(Fraction(B, A))
    v = sols.pop() if len(sols) == 1 else None
    return v if v is None else (int(v) if v.denominator == 1 else float(v))
