"""ข้อ 16 — There are 2, 3 or 4 common tangents. The answer is the option number.

``check`` counts the tangents for several distances; o lists the claims as (exactly, n) or (at most, n)."""
from fractions import Fraction

PARAMS = {'o': (('=', 1), ('=', 2), ('=', 3), ('=', 4), ('<', 5))}
ANSWER = 1
VARIANTS = [{'o': (('=', 2), ('=', 3), ('=', 1), ('=', 4), ('<', 5))}]


def solve(o=(('=', 1), ('=', 2), ('=', 3), ('=', 4), ('<', 5))):
    return o.index(('=', 1)) + 1


def check(o=(('=', 1), ('=', 2), ('=', 3), ('=', 4), ('<', 5))):
    seen = set()
    for d in (1, 2, 3):                          # radius 1, centres d apart
        # a line with the normal (cos t, sin t) and the offset c: |c| = 1 and |c − d·cos t| = 1
        lines = set()
        for c in (1, -1):
            for e in (1, -1):
                x = Fraction(c - e, d)
                if abs(x) <= 1:
                    for up in ((1, -1) if abs(x) < 1 else (0,)):
                        lines.add(max((x, up, c), (-x, -up, -c)))
        seen.add(len(lines))
    wrong = [k for k, (s, n) in enumerate(o, 1) if not (n in seen if s == '=' else max(seen) <= n)]
    return wrong[0] if len(wrong) == 1 else None

