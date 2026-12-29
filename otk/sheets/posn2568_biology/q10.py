"""Q10: facilitated diffusion uses no ATP, so both cells take glucose in at the same rate at the start (ข)."""

PICTURE = {
    'no_atp': 'carrier',
    'double': 'twice_carriers',
    'rival': 'competitor',
    'none': 'lipid_only',
}
# cell: (carriers against a normal cell, competitor present)
FACTS = {
    'carrier': (1, False),
    'twice_carriers': (2, False),
    'competitor': (1, True),
    'lipid_only': (0, False),
}
WANTED = {
    'no_atp': lambda f: f == (1, False),
    'double': lambda f: f[0] == 2,
    'rival': lambda f: f[1],
    'none': lambda f: f[0] == 0,
}


def solve(case='no_atp', parts=('carrier', 'twice_carriers', 'competitor', 'lipid_only')):
    return parts.index(PICTURE[case]) + 1


def check(case='no_atp', parts=('carrier', 'twice_carriers', 'competitor', 'lipid_only')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'no_atp', "parts": ('carrier', 'twice_carriers', 'competitor', 'lipid_only')}
VARIANTS = [{"case": c, "parts": ('competitor', 'carrier', 'lipid_only', 'twice_carriers')} for c in PICTURE if c != 'no_atp']
ANSWER = solve(**PARAMS)
