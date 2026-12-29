"""ข้อ 20 — Far provinces have good weather and เชียงใหม่ does not, so เชียงใหม่ is not far; nothing follows about นราธิวาส.

``good`` is what premise (ข) says about the weather of เชียงใหม่. The answer lists the valid conclusions by option number.
``check`` goes through every case of the two provinces."""
from itertools import product

PARAMS = {'good': False, 'converse': False}
ANSWER = '1'
VARIANTS = [{'good': True}, {'good': True, 'converse': True}]


def solve(good=False, converse=False):
    if not good:
        return '1'
    return '3' if converse else 'ไม่มี'      # far ⇒ good says nothing when the weather is good


def check(good=False, converse=False):
    # (far, good) for เชียงใหม่ and นราธิวาส
    cases = []
    for cf, cg, nf, ng in product((False, True), repeat=4):
        rule = all((not f or g) and (not converse or not g or f) for f, g in ((cf, cg), (nf, ng)))
        if rule and cg == good:
            cases.append((not cf, not nf, cf, nf))
    return ', '.join(str(i + 1) for i in range(4) if all(c[i] for c in cases)) or 'ไม่มี'
