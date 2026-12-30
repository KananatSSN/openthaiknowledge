"""ข้อ 19 — An upright mirror keeps two round or two square corners. The answer is the option number.

``check`` moves the mirror over the letter; o lists the slant of the mirror and the corners that are seen, round or square."""
PARAMS = {'o': [(0, 'rr'), (30, 'rr'), (0, 'rs'), (90, 'rs'), (90, 'rs')]}
ANSWER = 3
VARIANTS = [{'o': [(30, 'rr'), (0, 'rs'), (90, 'rs'), (90, 'rs'), (0, 'rr')]}]


def solve(o=[(0, 'rr'), (30, 'rr'), (0, 'rs'), (90, 'rs'), (90, 'rs')]):
    # corners of B: square on the left, round on the right
    upright = {'rr', 'ss'}
    level = {'rs'}
    good = [k for k, (slant, seen) in enumerate(o, 1) if (slant == 0 and seen not in upright) or (slant == 90 and seen not in level)]
    assert len(good) == 1
    return good[0]


def check(o=[(0, 'rr'), (30, 'rr'), (0, 'rs'), (90, 'rs'), (90, 'rs')]):
    corners = [(0, 0, 's'), (0, 3, 's'), (2, 0, 'r'), (2, 3, 'r')]
    for k, (slant, seen) in enumerate(o, 1):
        # directions across the mirror
        a, b = {0: (1, 0), 30: (9, 5), 90: (0, 1)}[slant]
        kept = set()
        for cut in range(-1, 40):
            for s in (1, -1):
                kept.add(''.join(sorted(c for x, y, c in corners if s * (2 * (a * x + b * y) - 2 * cut - 1) > 0)))
        if seen not in kept:
            return k
    return None

