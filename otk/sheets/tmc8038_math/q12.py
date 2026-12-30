"""ข้อ 12 — For a = b = 2 the value is 16, but the options give 1, 4⁴, 4⁴, 4⁴; none is right in general.

``check`` tests the options for many pairs; same = True compares (ab)^ab with a^(ab) · b^(ab) to test the method."""
PARAMS = {'same': False}
ANSWER = ()
VARIANTS = [{'same': True}]


def solve(same=False):
    if same:
        return (2,)
    a, b = 2, 3                                             # one pair is enough to refute
    values = (1, (a * b) ** (a * b), (a * b) ** (a + b), (a + b) ** (a * b))
    return tuple(k for k, v in enumerate(values, 1) if v == a ** b * b ** a)


def check(same=False):
    good = {1, 2, 3, 4}
    for a in range(1, 7):
        for b in range(1, 7):
            left = a ** (a * b) * b ** (a * b) if same else a ** b * b ** a
            values = (1, (a * b) ** (a * b), (a * b) ** (a + b), (a + b) ** (a * b))
            good &= {k for k, v in enumerate(values, 1) if v == left}
    return tuple(sorted(good))

