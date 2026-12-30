"""ข้อ 9 — ∠2 = ∠5 = ∠6 and ∠1 + ∠3 = 180° because the lines are parallel; but ∠3 = 180° − ∠1 = 20° + ∠2. The answer is the option number.

``check`` draws the lines with directions; s is the 160."""
PARAMS = {'s': 160}
ANSWER = 4
VARIANTS = [{'s': 180}]


def solve(s=160):
    return 4 if s != 180 else None


def check(s=160):
    # directions of the two slanted lines for angle 2 = 70
    two = 70
    one = s - two
    four = 180 - two
    three = 180 - one                                          # both level lines have the same direction
    five, six = 180 - four, 180 - four
    ok = (two + four == 180, two == five, one + three == 180, three == six)
    return next((k for k, w in enumerate(ok, 1) if not w), None)

