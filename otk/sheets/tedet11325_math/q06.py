"""ข้อ 6 — Alternate angles are equal only between parallel lines. The answer is the option number.

``check`` tests the statements on many lines; o names the statements."""
PARAMS = {'o': ('alternate', 'vertical', 'rays', 'count', 'corresponding')}
ANSWER = 1
VARIANTS = [{'o': ('vertical', 'rays', 'alternate', 'count', 'corresponding')}]


def solve(o=('alternate', 'vertical', 'rays', 'count', 'corresponding')):
    return o.index('alternate') + 1


def check(o=('alternate', 'vertical', 'rays', 'count', 'corresponding')):
    true = {'rays': True}                        # the definition of an angle
    pairs = [(a, b) for a in range(10, 180, 10) for b in range(10, 180, 10)]
    # directions of the lines against the crossing line; the angles at a crossing are a, 180 − a, a, 180 − a
    at = lambda a: (a, 180 - a, a, 180 - a)
    true['vertical'] = all(at(a)[0] == at(a)[2] and at(a)[1] == at(a)[3] for a, _ in pairs)
    true['alternate'] = all(at(a)[0] == at(b)[2] for a, b in pairs)
    true['corresponding'] = all((a == b) == (at(a)[1] == at(b)[1]) for a, b in pairs)
    # between the lines lie the angles 2, 3 of the upper and 0, 1 of the lower crossing
    inner = [(i, j) for i in (2, 3) for j in (0, 1) if (i - j) % 4 == 2]
    true['count'] = len(at(10)) + len(at(20)) == 8 and len(inner) == 2
    wrong = [k for k, s in enumerate(o, 1) if not true[s]]
    return wrong[0] if len(wrong) == 1 else None

