"""Q39: pollen of B cannot grow down the long style of A, so no zygote forms: a prezygotic barrier, which saves the
mother plant from spending food on offspring that would not live (ก)."""

PICTURE = {
    'pollen arrives, no fertilisation': 'short_tube',
    'pollen never exchanged': 'other_season',
    'hybrid dies early': 'embryo_dies',
    'hybrid cannot breed': 'sterile_hybrid',
}
# barrier: (pollen reaches the other flower?, a zygote forms?, the hybrid grows up?)
FACTS = {
    'short_tube': (True, False, False),
    'other_season': (False, False, False),
    'embryo_dies': (True, True, False),
    'sterile_hybrid': (True, True, True),
}
WANTED = {
    'pollen arrives, no fertilisation': lambda f: f[0] and not f[1],
    'pollen never exchanged': lambda f: not f[0],
    'hybrid dies early': lambda f: f[1] and not f[2],
    'hybrid cannot breed': lambda f: f[2],
}


def solve(case='pollen arrives, no fertilisation', parts=('short_tube', 'other_season', 'embryo_dies', 'sterile_hybrid')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pollen arrives, no fertilisation', parts=('short_tube', 'other_season', 'embryo_dies', 'sterile_hybrid')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pollen arrives, no fertilisation', "parts": ('short_tube', 'other_season', 'embryo_dies', 'sterile_hybrid')}
VARIANTS = [{"case": c, "parts": ('embryo_dies', 'short_tube', 'sterile_hybrid', 'other_season')} for c in PICTURE if c != 'pollen arrives, no fertilisation']
ANSWER = solve(**PARAMS)
